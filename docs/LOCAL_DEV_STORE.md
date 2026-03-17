# ONA Appstore – Local / Dev Mode (Ona Store)

Besides the **distribution** side (remote catalog, Flatpak/AppImage, ratings), ONA Appstore supports a **local repository–first** mode. It treats your local projects as first-class citizens: index manifests, build from source, and sync with your IDE.

## Why two modes?

| Mode | Purpose |
|------|--------|
| **Distribution** | Browse remote catalog, install Flatpak/AppImage, optional login for ratings. |
| **Local / Dev** | Index local CodeP/Ona projects; run and install from source; “Development” category. |

## Local-first value

- **Local-first:** Manifests live in your repo (e.g. `manifests/`); no middleman for your own apps.
- **Direct build:** Compile and run from source in your directory.
- **Dev-Sync:** Changes in your IDE can be reflected in the store’s “Development” category (e.g. re-index on save or on demand).

## Project layout (local store)

```
Ona/  (or appstore/systems/store-client/)
├── src/           # Rust core: indexer, integrator, updater
├── manifests/     # YAML app definitions
├── assets/        # Icons, screenshots
└── bin/           # Built binaries (ona-store)
```

## App manifest (YAML)

Each app is defined in a YAML file under `manifests/`. Same app can later be published to the distribution catalog.

```yaml
id: "ona.example.app"
name: "Dev Terminal"
version: "1.0.2"
source: "https://github.com/example/terminal.git"
build_system: "cargo"   # or make, meson, etc.
sandbox: true
```

Optional: `category`, `description`, `icon`, `desktop_file` path for system menu integration.

## Core components (Rust)

| Component | Responsibility |
|-----------|-----------------|
| **Indexer** | Scan `manifests/` (or configured dir) and build a local searchable DB (SQLite). |
| **Integrator** | Generate `.desktop` files so apps appear in the system menu. |
| **Updater** | Watch Git repos in manifests for new commits; flag updates. |

## CLI (ona-store)

```bash
# Index all apps from a manifests directory
ona-store --index /path/to/Ona/manifests

# Install an app from the local manifest (build + integrate)
ona-store --install dev-terminal

# Refresh store UI / local catalog
ona-store --refresh-ui
```

Optional future: `--watch` to re-index on manifest changes; `--list` to show indexed apps.

## Relation to distribution mode

- **Manifests** can be the source of truth for “my apps”; the same manifest format can feed the backend API (products.json v2.0) when you publish.
- **Indexer** output can populate the local SQLite cache used by the Rust client in distribution mode (e.g. “Development” category).
- **UI (GTK4):** One interface can show both “Remote” (from API) and “Development” (from local index).

## Comparison with other Linux stores

| Store type | Examples | ONA Appstore role |
|------------|----------|--------------------|
| Universal | Flathub, Snap | Distribution mode: Flatpak/AppImage, optional P2P. |
| Desktop frontends | GNOME Software, Discover | Our UI: GTK4, Noble Orange; can aggregate remote + local. |
| Local/dev | — | Local/Dev mode: manifest-based, build from source, dev-sync. |

This gives one app store that is both a **sovereign distribution** and your **local dev catalog** (Ona Store).
