# Store API

FastAPI backend for ONA Appstore: product catalog, ratings, optional auth (required only for rating/comment).

## Purpose

- Serve products (GET) to guests and logged-in users.
- Require login only for POST rate/comment; return 401 with clear message if unauthenticated.
- Enforce trust score / GitHub link and one-rating-per-user-per-product.

## Dependencies

- Python 3.11+
- FastAPI, SQLAlchemy, OAuth2 (e.g. GitHub), env from configs.

## Setup

```bash
cd systems/store-api
python -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt
# Set DB URL and OAuth secrets via configs or .env
uvicorn main:app --reload
```

## Ports / APIs

- Default: `8000`. See [docs/API_MAP.md](../../docs/API_MAP.md).

## Reference logic

- Auth: `optional_auth` dependency – 401 on write if no token.
- Rating: `verify_reviewer(user)`, duplicate check, then `calculate_noble_rating` / `calculate_weighted_rating`.
- See `auth.py`, `ratings.py`, `schemas.py` in this directory.
