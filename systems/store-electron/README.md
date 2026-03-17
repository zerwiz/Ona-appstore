# ONA Appstore – Electron app

Desktop app that opens the **web store UI** in a window. Use the same interface as the Cloudflare Pages site, without opening a browser.

## Behaviour

- **Local first:** If `public/store.html` exists next to the repo (e.g. `systems/../../public/store.html` when run from repo), it loads that file.
- **Bundled:** If `public/` is bundled inside the app (after build), it loads the bundled `store.html`.
- **Otherwise:** Loads the remote store URL (`STORE_WEB_URL` or default Cloudflare Pages URL).

Set `STORE_WEB_URL` to your Cloudflare Pages (or other) store URL if you deploy elsewhere.

## Run from repo

```bash
cd systems/store-electron
npm install
npm start
```

This uses the repo’s `public/store.html` (and related assets) so no server is required.

## Build installers

```bash
npm install
npm run dist
```

Output in `dist/` (AppImage on Linux, dmg on macOS, nsis on Windows). To ship the web UI offline, copy `../../public` into `systems/store-electron/public` before building so the builder includes it.

## Icon

Optional: add `public/icons/org.ona.Store.png` (e.g. 256×256) for the window/installer icon. You can export from `../store-app/icons/org.ona.Store.svg`.
