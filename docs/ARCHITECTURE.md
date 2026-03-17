# ONA Appstore – Architecture

## High-level architecture

```
┌─────────────────┐     ┌──────────────────┐     ┌─────────────────┐
│  ONA Appstore   │     │   Backend API    │     │  Flatpak /      │
│  Client (Rust)  │────▶│   (FastAPI)      │────▶│  AppImage       │
│  + SQLite       │     │   + PostgreSQL   │     │  remotes        │
└────────┬────────┘     └────────┬─────────┘     └─────────────────┘
         │                       │
         │ Optional auth         │ OAuth2 (GitHub/GitLab)
         │ for rate/comment      │ or local secret
         ▼                       ▼
┌─────────────────┐     ┌──────────────────┐
│  Local metadata │     │  Users, Ratings,  │
│  (apps, state)  │     │  Products, Repos  │
└─────────────────┘     └──────────────────┘
```

## Database schema (core)

| Table | Key fields | Purpose |
|------|------------|---------|
| **Products** | id, name, slug, version, manifest_url, category | Apps, themes, icons metadata |
| **Users** | id, username, email, trust_score, github_linked, is_active | Community identity; trust for rating |
| **Ratings** | id, user_id, product_id, stars, comment, is_verified, is_contributor, created_at | Source for Noble rating (last 50, weighted) |
| **Repositories** | id, product_id, git_url, branch | VCS link for “Help Code” |

## Auth flow (optional login)

- **Guest:** All GET endpoints and install flows work without token.
- **Write (rate, comment):** Require `Authorization`; if missing → `401` with message that login is required to contribute; browse and install stay open.
- **Implementation:** `optional_auth` decorator (or dependency) that:
  - Allows request through if token valid → attach `current_user`.
  - Blocks with 401 if token missing/invalid on write endpoints only.

## Rating and anti-spam

1. **Eligibility:** `verify_reviewer(user)` → must be active and (`trust_score >= 5` or `github_linked`).
2. **Uniqueness:** One rating per (user_id, product_id); duplicate → 400.
3. **Display:** `calculate_noble_rating(product_id)` = average of last 50 verified reviews; optionally `calculate_weighted_rating(reviews)` with 2× weight for `is_contributor`.
4. **Contributor weight:** If user contributed to the app’s repo (e.g. via GitHub), their review counts 2× in the displayed score.

## Backend API (summary)

- `GET /products` – List products (optional `?category=`). No auth.
- `GET /products/{id}` – Product detail + aggregate rating. No auth.
- `POST /products/{id}/rate` – Submit rating (body: stars, optional comment). **Requires auth.** Validates product exists, reviewer eligible, no duplicate.
- Comments can be same table as Ratings (comment field) or separate; same auth rule.

## Client (Rust)

- **Distribution mode:** Fetch catalog from API, maintain SQLite cache, call Flatpak (or AppImage) for install/update.
- **Local/Dev mode (ona-store):** Index `manifests/` (YAML), build from source, generate .desktop files; CLI: `ona-store --index`, `--install`, `--refresh-ui`. See [LOCAL_DEV_STORE.md](LOCAL_DEV_STORE.md).
- **Local DB:** Apps table: id, state (Installed | Update_Available | Cached), can_ona_access (agent link); indexer can fill “Development” from local manifests.
- **Agent protocol (planned):** JSON manifest per app so ONA agents can discover and invoke installed apps.

## Design and distribution

- **Theme:** Noble Orange (#E95420); Ubuntu 24.04 / GNOME 46 / libadwaita-inspired; 12px radius, dark surfaces.
- **Install:** One-liner `curl -sL https://ona.productions/install-store.sh | sudo bash` for store client.
- **Manifest:** products.json v2.0; compatibility: Ubuntu 24.04, GNOME 46, GTK4; `vcs.help_code_enabled` for “Help Code” link.
