# Scripts

DevOps and automation for ONA Appstore.

## Store app (GUI)

| Script | Description |
|--------|-------------|
| **start.sh** | Start the store app in the background. Saves PID to `scripts/.store-app.pid`. |
| **stop.sh** | Stop the store app started by `start.sh` (kills the saved PID). |
| **install.sh** | Install dependencies (requests) and add ONA Appstore to the application menu (desktop entry + icon). |
| **update.sh** | Update: `git pull` (if a repo), reinstall Python deps, refresh desktop/icon and icon cache. |

Run from repo root, e.g.:

```bash
./scripts/install.sh   # first-time install
./scripts/start.sh     # start store (background)
./scripts/stop.sh      # stop store
./scripts/update.sh    # update code and deps
```

## Download / upgrade from GitHub

| Script | Description |
|--------|-------------|
| **install-from-github.sh** | Clone repo from GitHub (or pull if already there) and run install. Default install dir: `~/.local/share/ona-appstore`. |
| **upgrade-from-github.sh** | Pull latest from GitHub and re-run update (deps, menu). If not installed, runs install-from-github.sh. |

One-liners for users:

```bash
# First-time install
curl -sL https://raw.githubusercontent.com/zerwiz/Ona-appstore/main/scripts/install-from-github.sh | bash

# Upgrade existing install
curl -sL https://raw.githubusercontent.com/zerwiz/Ona-appstore/main/scripts/upgrade-from-github.sh | bash
```

Optional: set `INSTALL_DIR`, `REPO_URL`, or `BRANCH` before running.

## APT (apt update / apt upgrade)

| Script | Description |
|--------|-------------|
| **add-apt-repo.sh** | Add ONA Appstore APT repo (run with sudo). Then `apt install ona-appstore` and `apt upgrade` work. |

```bash
curl -sL https://raw.githubusercontent.com/zerwiz/Ona-appstore/main/scripts/add-apt-repo.sh | sudo bash
sudo apt update
sudo apt install ona-appstore
```

To build and host the APT repo (for maintainers), see [packaging/apt/README.md](../packaging/apt/README.md).

## Other

- **deploy.sh** – Deploy API/frontend (placeholder).
- **backup.sh** – Backup DB and configs (placeholder).
- **migrate-db.sh** – Run DB migrations (placeholder).
