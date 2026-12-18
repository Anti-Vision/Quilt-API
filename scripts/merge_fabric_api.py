#!/usr/bin/env python3
"""Flatten the source-built Fabric API aggregate into one Quilt mod JAR payload."""

import argparse
import io
import json
import zipfile
from collections import defaultdict
from pathlib import Path


def normalize_entries(value):
    if value is None:
        return []
    return value if isinstance(value, list) else [value]


def safe_name(name):
    return not name.startswith("/") and ".." not in Path(name).parts


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--fabric-api-dir", required=True, type=Path)
    parser.add_argument("--output-dir", required=True, type=Path)
    parser.add_argument("--qapi-version", required=True)
    parser.add_argument("--minecraft-version", required=True)
    args = parser.parse_args()

    candidates = [
        p for p in (args.fabric_api_dir / "build" / "libs").glob("fabric-api-*.jar")
        if not any(tag in p.name for tag in ("-sources", "-javadoc", "-fatjavadoc", "-testmod"))
    ]
    if len(candidates) != 1:
        raise SystemExit(f"Expected exactly one source-built Fabric API aggregate JAR, found {len(candidates)}: {candidates}")

    aggregate_path = candidates[0]
    output = args.output_dir
    if output.exists():
        for item in output.rglob("*"):
            if item.is_file():
                item.unlink()
        for item in sorted(output.rglob("*"), reverse=True):
            if item.is_dir():
                item.rmdir()
    output.mkdir(parents=True, exist_ok=True)

    files = {}
    services = defaultdict(list)
    module_ids = []
    mixins = []
    access_wideners = []
    entrypoints = defaultdict(list)
    language_adapters = {}
    mixin_owners = {}

    def add_file(name, data, source):
        if not safe_name(name):
            raise SystemExit(f"Unsafe archive path from {source}: {name}")
        if name.endswith("/") or name in ("META-INF/MANIFEST.MF", "fabric.mod.json"):
            return
        upper = name.upper()
        if upper.startswith("META-INF/") and upper.endswith((".SF", ".RSA", ".DSA", ".EC")):
            return
        if name.startswith("META-INF/services/"):
            services[name].append(data)
            return
        previous = files.get(name)
        if previous is not None:
            if previous != data:
                raise SystemExit(f"Conflicting resource {name} found in {source}; refusing an unsafe merge")
            return
        files[name] = data

    with zipfile.ZipFile(aggregate_path) as aggregate:
        aggregate_meta = json.loads(aggregate.read("fabric.mod.json"))
        aggregate_id = aggregate_meta["id"]
        for info in aggregate.infolist():
            if info.is_dir() or info.filename.startswith("META-INF/jars/"):
                continue
            add_file(info.filename, aggregate.read(info.filename), aggregate_path.name)

        for item in aggregate_meta.get("jars", []):
            nested_path = item["file"] if isinstance(item, dict) else item
            with zipfile.ZipFile(io.BytesIO(aggregate.read(nested_path))) as module:
                meta = json.loads(module.read("fabric.mod.json"))
                module_id = meta["id"]
                if module_id in module_ids:
                    raise SystemExit(f"Duplicate Fabric API module ID: {module_id}")
                module_ids.append(module_id)

                for info in module.infolist():
                    if info.is_dir():
                        continue
                    add_file(info.filename, module.read(info.filename), module_id)

                for key, values in meta.get("entrypoints", {}).items():
                    entrypoints[key].extend(normalize_entries(values))
                for mixin in normalize_entries(meta.get("mixins")):
                    config = mixin.get("config") if isinstance(mixin, dict) else mixin
                    if config:
                        mixin_owners[config] = module_id
                    if mixin not in mixins:
                        mixins.append(mixin)
                widener = meta.get("accessWidener")
                if widener and widener not in access_wideners:
                    access_wideners.append(widener)
                for key, value in meta.get("languageAdapters", {}).items():
                    if key in language_adapters and language_adapters[key] != value:
                        raise SystemExit(f"Conflicting language adapter definition: {key}")
                    language_adapters[key] = value

    # Loom's annotation processor emits refmaps in module build outputs. The
    # aggregate's nested module jars do not consistently carry those files.
    refmaps = {}
    for refmap_path in args.fabric_api_dir.glob("*/build/**/*.json"):
        if "refmap" not in refmap_path.name.lower():
            continue
        data = refmap_path.read_bytes()
        if not data.strip():
            continue
        refmaps[refmap_path.name] = data

    missing_refmaps = []
    for config, module_id in mixin_owners.items():
        config_path = Path(config)
        stem = module_id + "-refmap.json"
        candidates = [stem, config_path.stem.replace(".mixins", "") + "-refmap.json"]
        selected = next((name for name in candidates if name in refmaps), None)
        if selected is None:
            # Search for a generated refmap within this module's own build tree.
            module_dir = args.fabric_api_dir / module_id
            local = next((p for p in module_dir.glob("build/**/*.json") if "refmap" in p.name.lower() and p.read_bytes().strip()), None)
            if local is not None:
                selected = local.name
                refmaps[selected] = local.read_bytes()
        if selected is None:
            missing_refmaps.append(f"{module_id}: {config}")
            continue
        refmap_target = selected
        files[refmap_target] = refmaps[selected]
        if config in files:
            mixin_json = json.loads(files[config].decode("utf-8"))
            mixin_json["refmap"] = refmap_target
            files[config] = (json.dumps(mixin_json, indent=2) + "\n").encode("utf-8")

    if missing_refmaps:
        raise SystemExit("Missing generated Mixin refmaps for: " + ", ".join(missing_refmaps))

    for name, chunks in services.items():
        lines = []
        for chunk in chunks:
            for line in chunk.decode("utf-8").splitlines():
                line = line.strip()
                if line and not line.startswith("#") and line not in lines:
                    lines.append(line)
        files[name] = ("\n".join(lines) + "\n").encode("utf-8")

    repo_root = Path(__file__).resolve().parent.parent
    license_dir = output / "META-INF" / "licenses"
    license_dir.mkdir(parents=True, exist_ok=True)
    (license_dir / "QAPI-MIT.txt").write_bytes((repo_root / "LICENSE").read_bytes())
    (license_dir / "FABRIC-API-APACHE-2.0.txt").write_bytes((args.fabric_api_dir / "LICENSE").read_bytes())
    (license_dir / "FABRIC-API-HEADER.txt").write_bytes((args.fabric_api_dir / "HEADER").read_bytes())

    if not module_ids or not mixins or not access_wideners:
        raise SystemExit("Fabric API module metadata is incomplete; refusing to create a flattened mod")

    provided_ids = sorted(set(module_ids + [aggregate_id]))
    metadata = {
        "schema_version": 1,
        "quilt_loader": {
            "group": "dev.antivision",
            "id": "qapi",
            "version": args.qapi_version,
            "provides": provided_ids,
            "metadata": {
                "name": "Quilt API",
                "description": "QAPI bundles Fabric API modules rebuilt from source for Quilt Loader.",
                "contact": {
                    "homepage": "https://github.com/Anti-Vision/Quilt-API",
                    "sources": "https://github.com/Anti-Vision/Quilt-API"
                },
                "license": ["MIT", "Apache-2.0"],
                "icon": "assets/fabric/icon.png"
            },
            "entrypoints": {key: values for key, values in sorted(entrypoints.items()) if values},
            "language_adapters": language_adapters,
            "depends": [
                {"id": "quilt_loader", "versions": ">=0.31.0-beta.4"},
                {"id": "fabricloader", "versions": ">=0.19.3"},
                {"id": "minecraft", "versions": args.minecraft_version}
            ],
            "intermediate_mappings": "net.fabricmc:intermediary"
        },
        "mixin": mixins,
        "access_widener": access_wideners
    }

    for name, data in files.items():
        target = output / name
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)

    (output / "quilt.mod.json").write_text(json.dumps(metadata, indent=2) + "\n", encoding="utf-8")

    print(f"Flattened {len(module_ids)} Fabric API modules from {aggregate_path.name}")
    print(f"Provided IDs: {', '.join(provided_ids)}")
    print(f"Copied {sum(name.endswith('.class') for name in files)} class files, {len(files)} resources, and {len(refmaps)} refmaps")
    print(f"Registered {len(mixins)} mixin configs, {len(access_wideners)} class tweakers, and {sum(map(len, entrypoints.values()))} entrypoints")
    print(f"Output: {output}")


if __name__ == "__main__":
    main()
