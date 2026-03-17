# ONA Appstore – Style Guide

## Design

- **Theme:** Noble Orange primary `#E95420`; Ubuntu 24.04 / GNOME 46 / libadwaita-inspired.
- **Cards:** Rounded 12px; dark surfaces (e.g. `#303030`); border `#454545`.
- **Buttons:** Primary = Noble Orange; secondary = transparent with border (e.g. “Help Code”).

## Copy

- **Store:** “ONA Appstore”. Tagline: Sovereign, local-first; login only to rate/comment.
- **Auth message:** “Login required to contribute. Browse & Install remain open.”
- **Install CTA:** “Execute Install” / “Deploy to ONA” acceptable; “Install” fine for generic UI.

## Code

- **Backend:** Python 3.11+, FastAPI, type hints; async where beneficial.
- **Client:** Rust; minimal dependencies; SQLite for local metadata.
- **Config:** TOML for client (e.g. nexus.toml → rename to store.toml if desired); env for API secrets.
