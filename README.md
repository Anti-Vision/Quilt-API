# Quilt API (QAPI)

**Fabric API compatibility for Quilt, built from source.**

Quilt API is a community-maintained compatibility distribution for Quilt Loader. The Minecraft 26.3 build compiles Fabric API directly from the upstream 26.3 source branch and packages the resulting build output with QAPI's Quilt metadata. It does not download or repackage the published Fabric API aggregate JAR.

## What this build does

- Provides a Quilt mod with the ID `qapi`.
- Targets Minecraft 26.3.
- Checks out the Fabric API 26.3 source at a pinned commit through a Git submodule.
- Compiles Fabric API modules locally using the upstream Gradle build.
- Packages the locally generated Fabric API aggregate output as a nested mod JAR.
- Preserves upstream Apache-2.0 licensing and attribution notices in the QAPI distribution.

**Important:** QAPI currently provides Fabric API compatibility. It is not a full reimplementation of every API formerly provided by QSL. Quilt-native APIs may be added as separate, tested modules.

## Installation

For Minecraft 26.3:

1. Install a compatible Quilt Loader (0.31.0-beta.4 or newer).
2. Put the QAPI JAR in your `mods` folder.
3. Do **not** also install a separate Fabric API JAR.

## Development

Requirements:

- JDK 25
- Git
- Gradle 9.2.1 or newer

Build from a fresh clone:

```bash
git clone --recurse-submodules https://github.com/Anti-Vision/Quilt-API.git
cd Quilt-API
gradle build
```

The Gradle build initializes the source submodule if needed, compiles Fabric API from source, and then packages the generated output into QAPI.

The distributable JAR is created at:

```
qapi-core/build/libs/quilt-api-1.0.0.jar
```

The upstream Fabric API source is pinned to a specific commit on its `26.3` branch to keep builds reproducible. To update it, update the submodule pointer intentionally and test the resulting build.

## Version support

| Minecraft | Status |
|---|---|
| 26.3 | Current target |
| Other Minecraft versions | Not yet built or tested |

Each Minecraft version needs its matching Fabric API source branch and a successful build and runtime test before it is advertised as supported.

## Project structure

- `qapi-core`: QAPI metadata and source-build packaging.
- `fabric-api`: Pinned upstream Fabric API source submodule.
- Future `qapi-*` modules: Quilt-native APIs, added as independent modules when implemented.

## Licensing

QAPI's original code is MIT-licensed. Fabric API source is licensed under Apache License 2.0. Its license and upstream header are retained in the QAPI JAR under `META-INF/licenses`. See [THIRD-PARTY-NOTICES.md](THIRD-PARTY-NOTICES.md).

## Contributing

Contributions should include tests and documentation for public API changes. Compatibility claims must be backed by successful builds and runtime tests on the stated Minecraft and Quilt Loader versions.
