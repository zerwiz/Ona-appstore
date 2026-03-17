# Store submission templates

Use these to get your app into Linux app stores (Flathub, AppImageHub) and system menus.

| File | Purpose |
|------|---------|
| **org.example.Ona.metainfo.xml** | AppStream metadata (name, description, screenshots). Required for store listing. |
| **org.example.Ona.yml** | Flatpak manifest for Flathub (build recipe). |
| **org.example.Ona.desktop** | Desktop entry so the app appears in the application menu. |

**Validation**

- `appstream-util validate org.example.Ona.metainfo.xml`
- `desktop-file-validate org.example.Ona.desktop`

**Icons:** Put `org.example.Ona.svg` in `hicolor/scalable/apps/` and optionally PNGs in `hicolor/128x128/apps/`. See [GETTING_APPS_IN_STORES.md](../GETTING_APPS_IN_STORES.md).
