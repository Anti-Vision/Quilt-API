# Quilt API (QAPI)

**A modern API foundation for Quilt-based Minecraft mods.**

Quilt API is a community-maintained library project intended to make mod development on Quilt straightforward. It provides a Quilt-focused project identity and a modular place for shared APIs, while supporting the established Fabric API ecosystem.

> **Development status:** Early scaffolding. This repository does not yet provide replacement implementations for QSL or Fabric API modules.

## Goals

- Support Quilt Loader as a first-class platform.
- Interoperate with Fabric API, including Fabric API modules required by dependent mods.
- Add Quilt-focused APIs where they provide genuine value.
- Keep modules independently maintainable and documented.
- Publish reproducible builds with explicit Minecraft and loader compatibility.

## Compatibility approach

Quilt API does **not** bundle, relocate, or silently duplicate Fabric API. Mods that use Fabric API should continue to declare the appropriate Fabric API modules as dependencies. Quilt API will add Quilt-specific functionality alongside that ecosystem and document any overlap clearly.

This avoids class conflicts and makes it clear which project provides each API.

## Repository layout

The project is being organised as a Gradle multi-project build:

- `qapi-core`: shared metadata and common utilities.
- `qapi-`* modules: focused APIs added as they become implemented and tested.

The initial source tree is intentionally small. Modules will only be advertised as available once they have real implementations and automated tests.

## Building

Requirements:
- JDK 21 for the initial Minecraft 1.21.x development baseline.
- Git.

Run:

```bash
./gradlew build
```

On Windows:

```powershell
.\gradlew.bat build
```

The Gradle wrapper will be added with the first build-tooling commit.

## Supported versions

| Minecraft | Status |
|---|---|
| 1.21.x | Planned initial development baseline |
| 26.x | Future compatibility target; requires its own toolchain and dependency validation |

A version is supported only when its build and test workflow passes.

## Contributing

Contributions should include tests and documentation for public API changes. Keep modules small, avoid depending on implementation details of other mods, and discuss breaking API changes before merging.

## License

This project is distributed under the MIT License. See [LICENSE](LICENSE).
