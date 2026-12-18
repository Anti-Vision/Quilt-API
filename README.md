<p align="center">
  <img src="assets/qapi-logo.svg" alt="Quilt API logo" width="220">
</p>

<h1 align="center">Quilt API (QAPI)</h1>

<p align="center"><strong>Fabric API compatibility for Quilt Loader, rebuilt from source.</strong></p>

QAPI is an independent, community-maintained compatibility distribution. It builds the upstream Fabric API source and combines its modules into one flattened Quilt mod JAR. It is not an official FabricMC or Quilt project.

## Compatibility

| Minecraft | Status |
|---|---|
| 26.3 | Build target; runtime testing required |
| Other versions | Not supported yet |

The release is intended for Quilt Loader 0.31.0-beta.4 or newer and Minecraft 26.3. Compatibility is not guaranteed for every Fabric mod.

## Installation

1. Install Quilt Loader 0.31.0-beta.4 or newer for Minecraft 26.3.
2. Put the QAPI JAR in your `mods` folder.
3. Do not install a second Fabric API JAR alongside QAPI.

QAPI advertises the Fabric API aggregate ID and the individual module IDs it contains, allowing mods that depend on `fabric-api` or those module IDs to resolve the dependency.

## Build from source

Requirements: JDK 25, Git, and Gradle 9.2.1 or newer.

```bash
git clone --recurse-submodules https://github.com/Anti-Vision/Quilt-API.git
cd Quilt-API
gradle build
```

The build compiles the pinned Fabric API source submodule, flattens its modules into the QAPI output, and runs packaging checks. The distributable is created at:

```
qapi-core/build/libs/quilt-api-1.0.0.jar
```

The upstream source revision is pinned by the Git submodule pointer. Update it deliberately and run build plus in-game tests before changing the supported version.

## Project structure

- `qapi-core`: QAPI identity, metadata, and packaging.
- `fabric-api`: upstream Fabric API source, included as a Git submodule.
- `scripts/configure_fabric_mixins.py`: applies the Minecraft 26.3-specific Loom mixin configuration.
- `scripts/merge_fabric_api.py`: validates and flattens the built module output.

## Licensing and attribution

QAPI's original code is MIT-licensed. The bundled upstream Fabric API code remains Apache-2.0-licensed. Its upstream license and header are retained in the distributed JAR. See [THIRD-PARTY-NOTICES.md](THIRD-PARTY-NOTICES.md).

Fabric API is maintained by its respective contributors. QAPI does not claim ownership of that code or imply endorsement by FabricMC or QuiltMC. Please review the third-party notices before redistributing modified builds.

## Reporting compatibility

Please include the Minecraft version, Quilt Loader version, QAPI version, affected mod, and full crash log. Build success alone does not establish runtime compatibility.
