# Public (Cloudflare Pages)

Static site for **ONA Appstore on the web**. Deploys from the `main` branch to Cloudflare Pages so the system runs both on the web (this site) and as a **downloadable app** (repo / Releases).

- **index.html** — Landing page: “Use this site” (Cloudflare Pages, login/admin) and “Download the app” (Releases, clone & run). Reads optional settings from `localStorage` (set via Admin).
- **store.html** — App store UI: loads catalog (admin catalog URL or default GitHub raw apps.json), shows app cards with Get / Repo. Users land here when they click "Open app store".
- **admin.html** — Admin: login (default password `ona-admin`) and settings (store name, tagline, catalog URL, GitHub URL). Settings are saved in the browser and applied on the landing page. Change the password in the script for production.
