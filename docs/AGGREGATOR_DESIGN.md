# ONA Appstore – Aggregator Design (GitHub & External Sources)

The store can work as an **aggregator**: a catalog that points to GitHub Releases and other URLs. No traditional repo (APT/Flatpak remotes) is required on our side; we host metadata and the UI handles download + install.

## Layers

| Layer | Role |
|-------|------|
| **Metadata** | Central `apps.json` (or API) mapping app id → name, source type (github / url), repo/url, format (AppImage, deb, Flatpak). |
| **Logic** | Backend/worker: GitHub API for latest release asset URL; version comparison; download and install. |
| **UI** | GTK4/Libadwaita: list apps from catalog, “Install” / “Update”, progress, “Manage installed”. |

## Catalog: apps.json

Hosted centrally (e.g. GitHub raw, or served by store API). Update catalog without releasing a new store app.

```json
{
  "apps": [
    {
      "id": "org.example.Ona",
      "name": "Ona Editor",
      "developer": "zerwiz",
      "source_type": "github",
      "source": "https://api.github.com/repos/zerwiz/Ona/releases/latest",
      "repo": "zerwiz/Ona",
      "format": "AppImage",
      "icon": "https://raw.githubusercontent.com/zerwiz/Ona/main/icon.png"
    },
    {
      "id": "com.example.DebApp",
      "name": "Deb App",
      "source_type": "url",
      "url": "https://example.com/app.deb",
      "format": "deb"
    }
  ]
}
```

- **source_type:** `github` | `url`
- **format:** `AppImage` | `deb` | `flatpak` (install path differs)

## Install engine

- **AppImage:** GET latest asset URL (e.g. from GitHub API), download to `~/Applications/`, `chmod +x`, optionally create `.desktop` in `~/.local/share/applications/`.
- **deb:** Download then `pkexec apt install -y <path>` or `dpkg -i`.
- **Flatpak:** `flatpak install --user <remote> <app-id>` or install from URL.

After install: record in local SQLite (see below) and write `.version` (or use DB version) for update checks.

## Update checker

- For each installed app with `repo` or `source`:
  - Fetch latest release (e.g. GitHub `tag_name`).
  - Compare with stored version (DB or `.version` file).
- If newer: show “Update” in UI and run install again (replace binary, update DB).

**Rate limits:** Cache “last checked” in SQLite; only re-check after 24h or on user “Check for updates”.

## Local SQLite: installed_apps

```sql
CREATE TABLE IF NOT EXISTS installed_apps (
    id TEXT PRIMARY KEY,
    name TEXT,
    current_version TEXT,
    install_path TEXT,
    repo_url TEXT,
    install_date DATETIME DEFAULT CURRENT_TIMESTAMP
);
```

- **record_installation(app_id, name, version, path, repo)** after successful install.
- **get_all_updates()** — list (id, repo, current_version), call GitHub (or source) for latest, return list of (app_id, latest_version).
- **uninstall_app(app_id)** — delete binary/AppImage, remove `.desktop` under `~/.local/share/applications/`, delete row.

## Desktop integration

After downloading an AppImage (or binary):

- Ensure `~/Applications` exists (or chosen install dir).
- Create `~/.local/share/applications/<app_id>.desktop` with `Name`, `Exec`, `Icon`, `Type=Application`, `Categories` so the app appears in the system menu.

## Paths (convention)

| Item | Path |
|------|------|
| AppImage binaries | `~/Applications/` |
| Desktop entries | `~/.local/share/applications/` |
| DB (store app) | `~/.config/ona-store/ona_store.db` |
| Version file (optional) | `<install_dir>/.version` |

## Store app (GTK4)

- **Controller (main.py):** Load `apps.json`, build list of rows (name, repo, Install/Update/Open).
- **On Install:** Resolve URL (e.g. GitHub latest asset), run install engine, create desktop entry, record in DB.
- **On Update:** Same as install; replace file and update DB version.
- **Manage:** List from `installed_apps`, show Uninstall.

See **systems/store-app/** for the Python GTK4 implementation (controller, DB, installer, updater).
