# ONA Appstore – Planning & Roadmap

## Vision

ONA Appstore is the **distribution layer** for the ONA multi-agent OS: the place users get tools, themes, and agents. Login is **optional**—required only for **rating and commenting**. Browsing and installing stay anonymous.

## Two modes

| Mode | Description | Doc |
|------|-------------|-----|
| **Distribution** | Remote catalog (API), Flatpak/AppImage, optional login for ratings, “Help Code.” | ARCHITECTURE, API_MAP |
| **Local / Dev (Ona Store)** | Local repo–first: YAML manifests, index & build from source, .desktop integration, “Development” category. | [LOCAL_DEV_STORE.md](LOCAL_DEV_STORE.md) |

One client can show both: remote apps + local/dev apps in a single UI (GTK4).

## Core principles

| Principle | Description |
|-----------|-------------|
| **Privacy first** | No user tracking or telemetry. Identity only when contributing. |
| **Guest-first** | Browse, search, install, update without account. |
| **Community when logged in** | Ratings and comments need auth; trust score and “Help Code” weight apply. |
| **Zero bloat** | Rust client, SQLite metadata, Flatpak/AppImage. |
| **Vendor neutral** | Flatpak, AppImage, OCI where applicable. |
| **Agent-ready** | Installed apps exposed to ONA agents for mission execution. |

## Feature matrix

| Feature | Guest | Logged in |
|---------|--------|-----------|
| Search / browse apps | ✅ | ✅ |
| Install / update | ✅ | ✅ |
| Local metadata (SQLite) | ✅ | ✅ Synced (e.g. ONA Sphere) |
| View ratings & comments | ✅ | ✅ |
| Submit 5-star rating | ❌ | ✅ |
| Submit comment | ❌ | ✅ (earns trust score) |
| “Help Code” weight | — | ✅ Contributors’ votes weighted 2× |

## Auth model

- **Optional identity:** OAuth2 (GitHub/GitLab) or local-first secret key; no email/password silos.
- **Soft wall:** Write endpoints (rate, comment) return 401 with message: *“Login required to contribute. Browse & Install remain open.”*
- **Trust:** Low trust score or no GitHub link → rating can stay private/pending until threshold.

## Rating logic

- **Displayed rating:** Average of last 50 **verified** community reviews (or weighted: contributors 2×).
- **Eligibility to submit:** `trust_score >= 5` or `github_linked == true`.
- **Anti-spam:** One rating per user per product; duplicate blocked with 400.

## Tech stack

- **Client:** Rust (speed, minimal footprint).
- **Local cache:** SQLite (`metadata.db`).
- **Backend API:** FastAPI (products, ratings, comments, optional auth).
- **Delivery:** Flatpak (primary), AppImage, OCI as needed.
- **UI:** Noble Orange (#E95420), Ubuntu 24.04 / GNOME 46 / libadwaita-inspired.

## Milestones

1. **Backend:** FastAPI + DB schema (Products, Users, Ratings, Repositories); optional_auth on write endpoints.
2. **Rating pipeline:** Noble rating (last 50, verified); weighted rating for contributors.
3. **Client (Rust):** Distribution mode: metadata sync, install via Flatpak, local SQLite.
4. **Local/Dev (ona-store):** Indexer (scan manifests/), integrator (.desktop), CLI: `--index`, `--install`, `--refresh-ui`. See LOCAL_DEV_STORE.md.
5. **Frontend:** Product cards, install flow, “Help Code” link; login modal only for rate/comment; optional “Development” tab from local index.
6. **Agent protocol:** JSON schema so ONA agents can discover and invoke installed apps.
7. **Aggregator store app (done):** Python GTK4 app in systems/store-app: apps.json catalog, GitHub/URL install, SQLite (installed_apps), update checker, .desktop integration. AppImage build via `.github/workflows/build-appimage.yml` on tag `store-v*`.

## UI/UX

All pages and screens (web + Electron) are planned in [UI_UX_PLANNING.md](UI_UX_PLANNING.md): landing, store, app detail, admin, search/filter, categories, profile, login, error states, and implementation order.

## Integration notes

- **WhyNot Productions:** Position as “Sovereign Depot” for ONA; optional identity for community.
- **Homepage one-liner:** `curl -sL https://ona.productions/install-store.sh | sudo bash`
- **Manifest:** Store format v2.0; compatibility flags for GNOME 46 / GTK4 / libadwaita.
