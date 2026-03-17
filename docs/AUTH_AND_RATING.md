# ONA Appstore – Auth and Rating Logic

## Optional login (guest-first)

- **Philosophy:** “Guest-First, Resident-Second”. Browse, search, install, update with no account. Login is “Proof of Identity” only for community actions (ratings, comments).
- **Implementation:** Decorator `optional_auth` (or FastAPI dependency) on write endpoints. If no valid token → 401 with message that login is required to contribute; browse and install remain open.

## Soft wall (code pattern)

```python
# optional_auth: allow request without user for GET; for POST rate/comment require token
# If token missing/invalid on write → HTTP 401 "Login required to contribute. Browse & Install remain open."
```

- **GET** product list, product detail, ratings (read): no auth.
- **POST** rate, comment: require `Authorization`; else 401.

## Reviewer verification

- **Active:** `user.is_active` must be true; else 403.
- **Trust:** `user.trust_score >= 5` **or** `user.github_linked`; else 403 “Community Trust Score too low to post public reviews.”
- **Duplicate:** At most one rating per (user_id, product_id); else 400 “You have already rated this product.”

## Noble rating (display)

- **Source:** Last 50 **verified** reviews for the product (ordered by `created_at` desc).
- **Formula:** `round(sum(stars) / count, 1)`; if no reviews → 0.0.

## Weighted rating (contributors)

- **Rule:** If the reviewer is a contributor to the app’s repo (`is_contributor`), weight = 2; else 1.
- **Formula:** `weighted_sum = sum(stars * weight)`, `total_weight = sum(weight)` → `round(weighted_sum / total_weight, 1)`.

## Trust and “Help Code”

- Log in via GitHub → contribution history can be used to set `is_contributor` for apps whose repo the user contributed to.
- Successful PR to an app repo can grant +10 Community Trust Score (documented in community README).
