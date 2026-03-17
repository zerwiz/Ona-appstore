# ONA Appstore – API Map

## Base

- **Title:** ONA Community App Store API
- **Version:** 2.0.0
- **Auth:** Optional. Required only for `POST /products/{id}/rate` (and any comment/write endpoints).

## Endpoints

### Product discovery (no auth)

| Method | Path | Description |
|--------|------|-------------|
| GET | `/products` | List products. Query: `category` (optional). Compatible with GNOME 46/GTK4. |
| GET | `/products/{product_id}` | Product detail + aggregate rating, manifest, VCS URL for “Help Code”. |

### Community (auth required)

| Method | Path | Description |
|--------|------|-------------|
| POST | `/products/{product_id}/rate` | Submit 5-star rating and optional comment. Body: `ReviewCreate` (stars, comment). Checks: product exists, user eligible (trust/github), no duplicate. Returns 201. |

### Errors

- **401** – Missing/invalid token on write: *“Login required to contribute. Browse & Install remain open.”*
- **403** – Trust score too low and no GitHub linked: *“Community Trust Score too low to post public reviews.”*
- **404** – Product not found.
- **400** – Duplicate rating: *“You have already rated this product.”*

## Auth

- **Header:** `Authorization: Bearer <token>` (or equivalent).
- **Acquisition:** OAuth2 (GitHub/GitLab) or local-first secret; no email/password.
- **Dependency:** `get_current_user` used only on write endpoints; returns `User` or raises 401.

## Schemas (conceptual)

- **ProductOut:** id, name, slug, version, category, compatibility, vcs_url, aggregate_rating, etc.
- **ReviewCreate:** stars (1–5), comment (optional string).
