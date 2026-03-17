# Changelog

## Unreleased

- **ONA Appstore** project scaffold and architecture saved.
- **Local/Dev mode (Ona Store):** Concept merged from “own appstore” / Ona: YAML manifests, Rust indexer/integrator/updater, CLI `ona-store --index`, `--install`, `--refresh-ui`, “Development” category. See LOCAL_DEV_STORE.md and systems/store-client/.
- **Getting apps into Linux stores:** GETTING_APPS_IN_STORES.md (Flathub, Snap, AppImageHub; AppStream, Flatpak manifest, .desktop, icons). Templates in docs/templates/.
- **Aggregator design:** AGGREGATOR_DESIGN.md (apps.json, GitHub/URL install, SQLite installed_apps, update checker, desktop integration).
- **Store app (GTK4):** systems/store-app — Python GTK4/Libadwaita UI, store_db, installer, updater, main controller; AppImage workflow on tag store-v*; SUBMIT_APP_TEMPLATE.md for developers.
- **Auth:** Optional login; required only for rating and commenting. Guest can browse and install.
- **Rating:** Noble rating (last 50 verified reviews); weighted rating for contributors (2×).
- **API:** FastAPI endpoints for products (GET) and rate (POST, auth required). See API_MAP.md.
- **Planned:** Agent-Access Protocol (JSON schema for ONA agents to discover and invoke installed apps).
- **Planned:** Rust client (SQLite cache, Flatpak install), frontend (Noble Orange theme).
