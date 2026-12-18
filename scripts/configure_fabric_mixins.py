#!/usr/bin/env python3
"""Configure Loom's built-in Mixin remapper for Fabric API modules."""
import sys
from pathlib import Path

root = Path(sys.argv[1])
patched = []
for module in sorted(p for p in root.iterdir() if p.is_dir()):
    build_file = module / "build.gradle"
    if not build_file.is_file() or not list(module.glob("src/**/resources/*.mixins.json")):
        continue
    text = build_file.read_text(encoding="utf-8")
    if "useLegacyMixinAp" in text:
        continue
    block = (
        "\n\nloom {\n"
        "    mixin {\n"
        "        useLegacyMixinAp = false\n"
        "    }\n"
        "}\n"
    )
    build_file.write_text(text.rstrip() + block, encoding="utf-8")
    patched.append(module.name)

print(f"Enabled Loom's built-in Mixin remapper in {len(patched)} modules: {', '.join(patched)}")
if not patched:
    raise SystemExit("No Fabric API modules with mixin configs were configured.")
