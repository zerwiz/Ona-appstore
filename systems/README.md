# Systems

All apps and services for ONA Appstore.

| Service | Purpose |
|---------|---------|
| **store-electron/** | **Electron desktop app** – opens the web store UI in a window. Same UI as Cloudflare Pages; runs locally or loads remote URL. `npm start` / `npm run dist`. |
| **store-api/** | FastAPI backend: products, ratings, optional auth. |
| **store-app/** | Python GTK4/Libadwaita aggregator: catalog (apps.json), install from GitHub/URL, SQLite installed_apps, update check, uninstall. Run: `python3 main.py`. |
| **store-client/** | Rust client (ona-store): distribution (Flatpak + API) and local/dev (manifests, indexer, `--index` / `--install` / `--refresh-ui`). |
| **frontend/** | Store UI (GTK4): product cards, install flow, “Help Code”, login for rate/comment; optional “Development” from local index. |

Each service has its own README with setup, ports, and APIs.
