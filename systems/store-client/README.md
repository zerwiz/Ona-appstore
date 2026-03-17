# Store Client (ona-store)

Rust client for ONA Appstore: **distribution mode** (remote catalog, Flatpak install) and **local/dev mode** (manifest index, build from source).

## Purpose

- **Distribution:** Sync with backend API, SQLite cache, install/update via Flatpak (or AppImage).
- **Local/Dev:** Index `manifests/` (YAML), run indexer/integrator/updater, expose “Development” apps in UI; CLI `ona-store --index`, `--install`, `--refresh-ui`.

## Layout (local mode)

```
store-client/
├── src/           # Rust: indexer, integrator, updater, API client
├── manifests/     # YAML app definitions (example included)
├── assets/
└── bin/
```

## CLI (ona-store)

```bash
ona-store --index /path/to/manifests   # Index apps into local DB
ona-store --install <app-id>           # Build + integrate (e.g. .desktop)
ona-store --refresh-ui                 # Refresh catalog for UI
```

## Dependencies

- Rust toolchain.
- Flatpak (for distribution installs).
- Git (for local manifest `source` repos).

See [docs/LOCAL_DEV_STORE.md](../../docs/LOCAL_DEV_STORE.md) for manifest format and design.
