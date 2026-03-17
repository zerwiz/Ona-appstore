# ONA Appstore – UI/UX Planning

Planning document for all pages and screens in the appstore (web + Electron). Aligns with [PLANNING.md](PLANNING.md), [ARCHITECTURE.md](ARCHITECTURE.md), and [STYLE_GUIDE.md](STYLE_GUIDE.md).

---

## Design principles

| Principle | UI/UX implication |
|-----------|--------------------|
| **Guest-first** | Browse, search, install visible without login. Log in only when rating/commenting. |
| **Privacy** | No tracking; minimal personal data. Clear what is public vs stored locally. |
| **Noble Orange** | Primary actions and accents: `#E95420`. Dark surfaces `#2d2d2d` / `#1a1a1a`, borders `#454545`. |
| **Clarity over flair** | Readable typography, high contrast, obvious CTAs. Rounded 12px cards, 8px buttons. |
| **Same UI everywhere** | Web (Cloudflare Pages) and Electron use the same pages; Electron is a window around the web UI. |

---

## Page inventory

### 1. Landing (Home)

| Item | Detail |
|------|--------|
| **File / route** | `index.html` (web), same in Electron if loading local `public/`. |
| **Purpose** | Entry point: explain the store, offer “Open app store”, “Log in / Admin”, “Download the app”. |
| **Audience** | Everyone (guest + logged-in). |
| **Key elements** | Site title (from admin settings), tagline, “Open app store” (→ store UI), “Log in / Admin” (→ admin), “Download the app” (Releases + clone/Electron), footer: Log in, Admin, developer credit. |
| **UX notes** | Single column, centered; primary CTA = “Open app store”. Optional settings (from admin) override title/tagline/GitHub URL. |
| **Status** | Done. |

---

### 2. Store (Catalog)

| Item | Detail |
|------|--------|
| **File / route** | `store.html`. |
| **Purpose** | List apps from catalog; each card has Get / Repo. User can browse and open app store UI. |
| **Audience** | Everyone. |
| **Key elements** | Header “ONA Appstore”, “← Back to home” (→ index). Grid/list of app cards: name, developer · repo · format, **Get** (→ GitHub Releases), **Repo** (→ GitHub). Loading and error states. |
| **UX notes** | Catalog URL from admin (localStorage) or default (GitHub raw `apps.json`). Empty state: “No apps in the catalog yet.” Error: “Could not load app catalog. Check the catalog URL in Admin.” |
| **Status** | Done. |

---

### 3. App detail (single app)

| Item | Detail |
|------|--------|
| **File / route** | `app.html?id=<app-id>` or `app/<slug>.html` (to be added). |
| **Purpose** | One app: description, screenshots, rating, Install/Get, “Help Code” (VCS), reviews. Place to rate/comment (soft wall: login required). |
| **Audience** | Everyone for view; logged-in only for rate/comment. |
| **Key elements** | App name, icon, short description, compatibility (e.g. format, OS). **Get / Install** CTA. **Help Code** (link to repo). Aggregate rating (e.g. stars + “Last 50 reviews”). List of reviews (optional comment). **Rate / Write review** (opens login if guest). Back to store. |
| **UX notes** | If guest clicks “Rate” or “Comment”, show inline message: “Login required to contribute. Browse & Install remain open.” with link to login. Reuse Noble Orange for primary button; secondary for Help Code. |
| **Status** | Planned. |

---

### 4. Admin (login)

| Item | Detail |
|------|--------|
| **File / route** | `admin.html` (login form visible when not authenticated). |
| **Purpose** | Authenticate admin; then show settings. |
| **Audience** | Site/admin owner. |
| **Key elements** | Password field, “Log in” button. Error message if wrong. On success: show settings panel (same page). “← Back to site”. |
| **UX notes** | Session in sessionStorage; no separate “login page” URL. Default password documented; must be changed for production. |
| **Status** | Done. |

---

### 5. Admin (settings)

| Item | Detail |
|------|--------|
| **File / route** | `admin.html` (settings form after login). |
| **Purpose** | Configure store name, tagline, catalog URL, GitHub/contact URL. |
| **Audience** | Logged-in admin. |
| **Key elements** | Fields: Store name, Tagline, Catalog URL (apps.json), GitHub / contact URL. “Save settings”, “Log out”. Short note that settings are stored in browser and used by landing (and store catalog URL). |
| **UX notes** | Save to localStorage; landing and store read from it. Optional: “Preview” or immediate feedback on save. |
| **Status** | Done. |

---

### 6. Search and filter (catalog)

| Item | Detail |
|------|--------|
| **File / route** | Part of `store.html` or a dedicated view. |
| **Purpose** | Filter catalog by search query and/or category. |
| **Audience** | Everyone. |
| **Key elements** | Search input (by name, developer, id). Optional category dropdown or tabs (e.g. All, Development, Themes) if catalog supports categories. |
| **UX notes** | Client-side filter on loaded `apps` is enough for small catalogs; later can be API-driven. |
| **Status** | Planned. |

---

### 7. Categories / discovery

| Item | Detail |
|------|--------|
| **File / route** | Could be `store.html?category=...` or a “Categories” section on store. |
| **Purpose** | Browse by category (e.g. from app manifest/catalog). |
| **Audience** | Everyone. |
| **Key elements** | List or chips of categories; selecting one filters the grid. Optional “Featured” or “Development” (local) section. |
| **UX notes** | Depends on catalog schema (e.g. `category` in apps.json). Can be phase 2. |
| **Status** | Planned. |

---

### 8. User profile (logged-in)

| Item | Detail |
|------|--------|
| **File / route** | `profile.html` or `/profile` (when backend auth exists). |
| **Purpose** | Show user’s trust score, linked GitHub, and their reviews. Optional: edit display name. |
| **Audience** | Logged-in users only. |
| **Key elements** | Username/avatar, trust score, “Linked GitHub” badge. List of “Your reviews” with link to app. Log out. |
| **UX notes** | Only needed when backend auth (OAuth2) is in place. Guest users don’t see this. |
| **Status** | Planned (post–backend auth). |

---

### 9. Login / auth callback

| Item | Detail |
|------|--------|
| **File / route** | `login.html` or redirect from OAuth2 provider. |
| **Purpose** | Let user sign in (e.g. GitHub/GitLab) to enable rating and comments. |
| **Audience** | Guests who tap “Rate” or “Comment” or “Log in”. |
| **Key elements** | “Log in with GitHub” (and optionally “Log in with GitLab”). Redirect back to app detail or store after success. |
| **UX notes** | Soft wall: show “Login required to contribute…” when guest tries to write; link to this page. |
| **Status** | Planned (with store-api auth). |

---

### 10. Install flow / progress (desktop app)

| Item | Detail |
|------|--------|
| **Context** | GTK4/Python store-app or Electron; not the web UI itself. |
| **Purpose** | Show download/install progress when user clicks Install in the desktop client. |
| **Audience** | Users running the native/Electron app. |
| **Key elements** | Progress bar or spinner, “Installing…”, success “Installed” or error message. Optional “Open” after install. |
| **UX notes** | Web store UI can link to “Get” (Releases); actual install happens in the desktop app. If we add in-browser “Install” later, this would be a modal or inline state. |
| **Status** | Partially in store-app (Python); not in web yet. |

---

### 11. Error and empty states

| Page | Empty / error handling |
|------|------------------------|
| **Store** | Loading: “Loading apps…”. Empty: “No apps in the catalog yet.” Error: “Could not load app catalog. Check the catalog URL in Admin.” |
| **App detail** | 404 or invalid id: “App not found” + link back to store. |
| **Admin** | Wrong password: inline “Wrong password.” |
| **Landing** | No special error; optional “Catalog unavailable” if we ever ping catalog from landing. |

---

## User flows (high level)

1. **Guest browses and gets an app**  
   Landing → Open app store → Store → (optional App detail) → Get → GitHub Releases. No login.

2. **Guest wants to rate**  
   Store or App detail → Rate / Comment → “Login required to contribute…” → Login (when implemented) → back to app → submit rating.

3. **Admin configures site**  
   Landing → Log in / Admin → Admin login → Settings → Save. Landing and store reflect new name, tagline, catalog URL.

4. **User downloads desktop app**  
   Landing → Download the app → Releases or clone → run Electron (or GTK4 app) → same store UI in a window (or native catalog + install).

---

## Cross-cutting UI

- **Header** (store + app detail): “ONA Appstore” (link to home), optional global “Log in” when backend auth exists.
- **Footer** (landing, store): Developer credit, Log in, Admin, “Back to home” where relevant.
- **Responsiveness** : Layouts work on small viewports (stack cards, full-width CTAs). Electron window min width/height already set (e.g. 600×400).

---

## Implementation order (suggested)

| Priority | Page / feature | Notes |
|----------|----------------|-------|
| Done | Landing, Store, Admin (login + settings) | Current scope. |
| 1 | App detail (`app.html`) | Needed for ratings and “Help Code” per app. |
| 2 | Search/filter on store | Client-side filter on catalog. |
| 3 | Login/auth callback + soft wall | Depends on store-api OAuth2. |
| 4 | Categories on store | When catalog has categories. |
| 5 | User profile | After auth and backend user model. |
| 6 | Install progress in web (if ever) | Optional; desktop app already handles install. |

---

## References

- [PLANNING.md](PLANNING.md) – Vision, principles, feature matrix, auth.
- [ARCHITECTURE.md](ARCHITECTURE.md) – Backend, DB, rating logic.
- [STYLE_GUIDE.md](STYLE_GUIDE.md) – Noble Orange, copy, components.
- [API_MAP.md](API_MAP.md) – Endpoints for products and ratings when building app detail and auth.
