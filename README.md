# Quilt API (QAPI)

**One Quilt library download, with Fabric API compatibility included.**

Quilt API is a community-maintained library bundle for Quilt. The first release target packages the upstream Fabric API distribution as a nested mod JAR, so players can install QAPI without separately downloading Fabric API.

## What this first build does

- Provides a Quilt mod with the ID `qapi`.
- Nests the upstream Fabric API aggregate JAR inside the QAPI distribution.
- Lets Quilt Loader discover Fabric API and its own nested modules through the standard nested-mod mechanism.
- Keeps upstream Fabric API unmodified instead of copying or relocating its classes.
- Establishes a Java/Gradle project and a test/CI baseline for future Quilt-native APIs.

**Important:** this is the initial compatibility bundle, not yet a full reimplementation of every API formerly provided by QSL. Quilt-native APIs will be added as separate, tested modules.

## Installation

For the initial Minecraft 1.21.1 build:

1. Install Quilt Loader for Minecraft 1.21.1.
2. Put the QAPI JAR in your `mods` folder.
3. Do **not** also install the standalone Fabric API JAR. QAPI already contains it.

Installing both QAPI and a separate Fabric API copy can create a duplicate `fabric-api` mod ID.

## Development

Requirements:
- JDK 21
- Gradle 8.8 or newer compatible Gradle 8.x

Build:

```bash
gradle build
```

The distributable JAR is created at:

```
qapi-core/build/libs/quilt-api-0.1.0-SNAPSHOT.jar
```

The build also runs the QAPI core unit tests.

## Version support

| Minecraft | Status |
|---|---|
| 1.21.1 | Initial development target |
| Other 1.21.x versions | Not yet built or tested |
| 26.1+ | Not yet built or tested |

Each Minecraft version needs a matching Fabric API artifact and a separate successful build/test run before it is advertised as supported.

## Project structure

- `qapi-core`: QAPI metadata, shared identity, and the distributable nested-Fabric-API bundle.
- Future `qapi-*` modules: Quilt-native APIs, added as independent modules when implemented.

## Licensing

QAPI's original code is MIT-licensed. The nested Fabric API JAR remains an upstream, unmodified third-party artifact under its own Apache-2.0 license. See [THIRD-PARTY-NOTICES.md](THIRD-PARTY-NOTICES.md).

## Contributing

Contributions should include tests and documentation for public API changes. Compatibility claims must be backed by successful builds and runtime tests on the stated Minecraft and Quilt Loader versions.
