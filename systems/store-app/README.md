# Store App (GTK4)

Python GTK4/Libadwaita app for ONA Appstore: **aggregator** UI that lists apps from `apps.json`, installs from GitHub Releases (and other URLs), tracks installed apps in SQLite, and supports update check + uninstall.

## Purpose

- Browse catalog (from local `apps.json` or remote URL).
- Install AppImage / .deb from GitHub or direct URL; create .desktop entry; record in DB.
- Check for updates (GitHub tag vs stored version); show Update button.
- Manage installed apps (uninstall, open).

## Dependencies

- Python 3.10+
- GTK4, Libadwaita: `sudo apt install python3-gi python3-gi-cairo gir1.2-gtk-4.0 gir1.2-adw-1`
- `pip install -r requirements.txt` (requests)

## Run from source

```bash
cd systems/store-app
pip install -r requirements.txt   # or: pip install --user requests
python3 main.py
```

## Install to application menu

So the store appears in your system application menu with the ONA Appstore icon:

```bash
cd systems/store-app
./install-to-menu.sh
```

This copies the icon to `~/.local/share/icons/hicolor/scalable/apps/org.ona.Store.svg` and adds a desktop entry to `~/.local/share/applications/org.ona.Store.desktop` (with `Exec` pointing at this install’s `main.py`). You can then launch “ONA Appstore” from your app launcher.

## Paths

- **Binaries (AppImage):** `~/Applications/`
- **Desktop entries:** `~/.local/share/applications/`
- **DB:** `~/.config/ona-store/ona_store.db` (or local `ona_store.db` in dev)

## Catalog

Set `APPS_JSON_URL` or place `apps.json` next to `main.py`. See [docs/AGGREGATOR_DESIGN.md](../../docs/AGGREGATOR_DESIGN.md).

## Package as AppImage

See root `.github/workflows/build-appimage.yml` (builds store AppImage on tag push). Or use `appimagetool` with an AppDir containing this code + AppRun + org.ona.store.desktop.
