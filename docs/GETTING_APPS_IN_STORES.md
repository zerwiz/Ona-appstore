# Getting Your Apps Into Linux App Stores

To appear in Linux software centers (GNOME Software, KDE Discover, etc.), focus on the **universal** distribution formats. Stores primarily pull from **Flathub** and **Snap Store**; **AppImageHub** is a directory for portable apps.

## Overview

| Store | Format | Audience | Sandboxing | Requirement |
|-------|--------|----------|------------|-------------|
| **Flathub** | Flatpak | Fedora, Mint, SteamOS, many distros | Strong | Manifest + AppStream |
| **Snap Store** | Snap | Ubuntu, derivatives | Strong | snapcraft.yaml, upload to snapcraft.io |
| **AppImageHub** | AppImage | All distros (portable) | Optional | AppImage + AppStream, host on GitHub Releases |

**Essential for all:** An **AppStream metadata** file (`.metainfo.xml`) so stores can show name, description, screenshots, icons, and categories.

---

## 1. Flathub (Flatpak)

- **How:** Submit a manifest (YAML) to the Flathub GitHub repo. They build and publish.
- **Steps:**
  1. Create **AppStream** `.metainfo.xml` (description, screenshots, categories).
  2. Write a **Flatpak manifest** (dependencies, build instructions, `app-id`, runtime/sdk).
  3. Fork [Flathub](https://github.com/flathub/flathub), add your app in a folder named by app-id, open a PR.
  4. After merge, the app is built and appears in GNOME Software, Discover, Flathub.org.

Templates: [docs/templates/](templates/) — `*.metainfo.xml`, `*.yml` (Flatpak).

---

## 2. Snap Store (Snapcraft)

- **How:** Package with `snapcraft`, upload via snapcraft.io.
- **Steps:**
  1. Add `snapcraft.yaml` in the project root.
  2. Run `snapcraft` to build a `.snap` file.
  3. Create a developer account at snapcraft.io; register the app name: `snapcraft register <app-name>`.
  4. Upload: `snapcraft upload --release=stable <file>.snap`.

---

## 3. AppImageHub

- **How:** Build an AppImage (e.g. with `appimagetool`), host on GitHub Releases; submit to AppImageHub.
- **Steps:**
  1. Package the app as AppImage (AppDir + AppRun + `.desktop` + icons).
  2. Upload the AppImage to GitHub Releases.
  3. Submit to AppImageHub (they validate desktop file and AppStream).

---

## Required: AppStream metadata

Without AppStream, stores cannot show:

- High-resolution icons  
- Screenshots  
- Categories (Office, Games, Development, etc.)  
- Developer name and links  

**Validation:** `appstream-util validate org.example.App.metainfo.xml`

---

## Required: Desktop Entry (.desktop)

So the app appears in the application menu:

- **Path (in Flatpak):** `/app/share/applications/org.example.App.desktop`
- **Fields:** `Name`, `Comment`, `Exec`, `Icon`, `Type=Application`, `Categories`, `Keywords`
- **Validation:** `desktop-file-validate org.example.App.desktop`

Template: [docs/templates/](templates/) — `*.desktop`

---

## Required: Icons

- **Scalable (SVG):** `/app/share/icons/hicolor/scalable/apps/org.example.App.svg`
- **Fixed (PNG):** `/app/share/icons/hicolor/<WIDTH>x<HEIGHT>/apps/org.example.App.png`  
  Example: `128x128` for 128×128 PNG.

In Flatpak manifest: copy icons into these paths during build.

---

## ONA Appstore relation

- **Publishing to Flathub/Snap/AppImageHub** gets your app into system stores.
- **ONA Appstore** can then list the same app (by id/name/source) in its **aggregator** catalog (`apps.json`) and point to GitHub Releases or Flathub for install. See [AGGREGATOR_DESIGN.md](AGGREGATOR_DESIGN.md).
