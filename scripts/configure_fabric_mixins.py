#!/usr/bin/env python3
"""Enable Loom Mixin annotation processing in Fabric API modules that ship mixins."""
import json
import re
import sys
from pathlib import Path

root = Path(sys.argv[1])
patched = []
missing = []
for module in sorted(p for p in root.iterdir() if p.is_dir()):
    build_file = module / "build.gradle"
    if not build_file.is_file():
        continue
    configs = list(module.glob("src/**/resources/*.mixins.json"))
    if not configs:
        continue
    text = build_file.read_text(encoding="utf-8")
    if "defaultRefmapName" in text:
        continue
    # Loom's mixin extension wires Sponge Mixin's annotation processor into JavaCompile.
    block = (
        "\n\nloom {\n"
        "    mixin {\n"
        f'        defaultRefmapName = "{module.name}-refmap.json"\n'
        "    }\n"
        "}\n"
        "\ndependencies {\n"
        '    annotationProcessor "net.fabricmc:sponge-mixin:0.17.3+mixin.0.8.7"\n'
        '    if (project.configurations.findByName("clientAnnotationProcessor") != null) add("clientAnnotationProcessor", "net.fabricmc:sponge-mixin:0.17.3+mixin.0.8.7")\n'
        '    if (project.configurations.findByName("mixinConfigAnnotationProcessor") != null) add("mixinConfigAnnotationProcessor", "net.fabricmc:sponge-mixin:0.17.3+mixin.0.8.7")\n'
        "}\n"
    )
    build_file.write_text(text.rstrip() + block, encoding="utf-8")
    patched.append(module.name)

print(f"Enabled Loom refmap generation in {len(patched)} modules: {', '.join(patched)}")
if not patched:
    raise SystemExit("No Fabric API modules with mixin configs were patched; refusing to build without refmap setup.")
