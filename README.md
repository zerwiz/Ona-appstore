# ONA Appstore

**A sovereign, local-first app store for Linux.** Browse and install apps from GitHub and other sources—no account required. Optional login only for ratings and comments.

By **[Zerwiz](https://whynotproductions.netlify.app/) · [WhyNot Productions](https://whynotproductions.netlify.app/)**.

[![Platform](https://img.shields.io/badge/platform-Linux-lightgrey)](https://github.com/zerwiz/Ona-appstore)
[![Store](https://img.shields.io/badge/ONA-Appstore-E95420)](https://github.com/zerwiz/Ona-appstore)

---

## Two ways to use ONA Appstore

| Use | Description |
|-----|--------------|
| **On Cloudflare Pages (web)** | The site (landing + admin + store UI) deploys from `public/` on the `main` branch. Users visit the URL, open the store, log in to admin. No install. |
| **Download (desktop)** | **Electron app** in `systems/store-electron/`: opens the same web store UI in a window. Run `npm start` from that folder, or build AppImage/dmg/nsis with `npm run dist`. Alternatively: GTK4 Python app in `systems/store-app/` (Linux, `./scripts/install.sh`). |

Both use the same store UI (web); the Electron app is the downloadable version that opens it in a desktop window.

---

## Features

- **Privacy first** — No tracking or telemetry. Use the store without an account.
- **Guest-first** — Search, install, and update without signing in. Log in only to rate or comment.
- **Aggregator** — GTK4 app that lists software from a catalog (`apps.json`), installs AppImages (and more) from GitHub Releases, and tracks what you have installed.
- **Application menu** — Install once and launch “ONA Appstore” from your system app launcher with a single icon.
- **Update check** — The store compares installed versions with the latest GitHub release and shows an **Update** button when available.
- **Two modes (roadmap)** — *Distribution* (remote catalog, ratings, Flatpak/AppImage) and *Local/Dev* (YAML manifests, build from source). See [docs/PLANNING.md](docs/PLANNING.md).

---

**Cloudflare Pages:** Connect [zerwiz/Ona-appstore](https://github.com/zerwiz/Ona-appstore) in [Cloudflare Dashboard](https://dash.cloudflare.com) → Pages → Create project → Git; set Build output directory to `public/`. The site then runs on the web. The desktop app is separate (clone or download from Releases).

---

## Quick start

### Option 1: Electron app (opens web store UI)

```bash
git clone https://github.com/zerwiz/Ona-appstore.git
cd Ona-appstore/systems/store-electron
npm install
npm start
```

The window loads the store UI (local `public/store.html` or the Cloudflare Pages URL). Build installers: `npm run dist` (output in `dist/`).

### Option 2: GTK4 app (Linux, install from catalog)

```bash
git clone https://github.com/zerwiz/Ona-appstore.git
cd Ona-appstore
./scripts/install.sh
./scripts/start.sh
```

### Option 3: Download from GitHub (one-liner)

```bash
# Install (clone + install)
curl -sL https://raw.githubusercontent.com/zerwiz/Ona-appstore/main/scripts/install-from-github.sh | bash

# Upgrade (pull latest + reinstall deps/menu)
curl -sL https://raw.githubusercontent.com/zerwiz/Ona-appstore/main/scripts/upgrade-from-github.sh | bash
```

Default install dir: `~/.local/share/ona-appstore`. Set `INSTALL_DIR`, `REPO_URL`, or `BRANCH` to override.

### Option 4: APT (apt update / apt upgrade)

After the repo is hosted (see [packaging/apt/README.md](packaging/apt/README.md)):

```bash
curl -sL https://raw.githubusercontent.com/zerwiz/Ona-appstore/main/scripts/add-apt-repo.sh | sudo bash
sudo apt update
sudo apt install ona-appstore
```

Upgrade later: `sudo apt update && sudo apt upgrade`.

### Option 5: One-liner (when available)

```bash
curl -sL https://ona.productions/install-store.sh | sudo bash
```

---

## Scripts

Run from the **repo root**:

| Script | Description |
|--------|-------------|
| `./scripts/install.sh` | First-time install: dependencies + desktop entry and icon. |
| `./scripts/start.sh`  | Start the store app in the background. |
| `./scripts/stop.sh`   | Stop the store app (if started via `start.sh`). |
| `./scripts/update.sh` | Update code (git pull), reinstall deps, refresh menu and icon. |
| `./scripts/install-from-github.sh` | Clone repo from GitHub and run install (for users without git clone). |
| `./scripts/upgrade-from-github.sh` | Pull latest and re-run update; or install if not present. |
| `./scripts/add-apt-repo.sh` | Add APT repo (run with sudo) so `apt install ona-appstore` and `apt upgrade` work. |

After `install.sh`, you can also launch **ONA Appstore** from your application menu.

---

## Repository structure

| Path | Purpose |
|------|---------|
| [boot/](boot/) | Bootstrap scripts and service config |
| [systems/store-electron/](systems/store-electron/) | Electron app – opens web store UI in a desktop window |
| [systems/store-app/](systems/store-app/) | GTK4 store app (catalog, install, update, SQLite) |
| [systems/store-api/](systems/store-api/) | FastAPI backend (products, ratings, optional auth) |
| [systems/store-client/](systems/store-client/) | Rust client (planned: Flatpak, local manifests) |
| [docs/](docs/) | Planning, architecture, API map, guides |
| [docs/templates/](docs/templates/) | AppStream, Flatpak manifest, .desktop templates |
| [scripts/](scripts/) | start, stop, install, update, install-from-github, upgrade-from-github, add-apt-repo |
| [packaging/apt/](packaging/apt/) | APT repo: build .deb, generate repo layout, host so apt update/upgrade work |
| [configs/](configs/) | Environment configs |
| [tests/](tests/) | Integration, e2e, load |

---

## Documentation

- [PLANNING.md](docs/PLANNING.md) — Vision, principles, roadmap
- [UI_UX_PLANNING.md](docs/UI_UX_PLANNING.md) — All pages (landing, store, app detail, admin, search, auth), flows, implementation order
- [ARCHITECTURE.md](docs/ARCHITECTURE.md) — Backend, auth, rating logic
- [AGGREGATOR_DESIGN.md](docs/AGGREGATOR_DESIGN.md) — Catalog, install engine, SQLite
- [GETTING_APPS_IN_STORES.md](docs/GETTING_APPS_IN_STORES.md) — How to get your app on Flathub, Snap, AppImageHub
- [SUBMIT_APP_TEMPLATE.md](docs/SUBMIT_APP_TEMPLATE.md) — Add your app to the ONA Appstore catalog

---

## Adding your app to the catalog

Edit [systems/store-app/apps.json](https://github.com/zerwiz/Ona-appstore/blob/main/systems/store-app/apps.json) (or the catalog URL your store uses) and add an entry. See [docs/SUBMIT_APP_TEMPLATE.md](docs/SUBMIT_APP_TEMPLATE.md) for the JSON format and fields.

---

## Requirements

- **Linux** with a graphical session (GTK4/Libadwaita)
- **Python 3.10+** and **pip** (for the store app)
- System packages (e.g. Ubuntu/Debian): `python3-gi`, `gir1.2-gtk-4-0`, `gir1.2-adw-1`

---

## Contributing

See **[CONTRIBUTING.md](CONTRIBUTING.md)** for how to report bugs, submit code changes, and add apps to the catalog.

## License

This project is licensed under the **MIT License** — see [LICENSE](LICENSE).
