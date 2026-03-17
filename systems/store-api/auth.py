"""
ONA Appstore – Optional auth: required only for rating/comment (write).
Guest can browse and install; 401 on write if no token.
"""
from functools import wraps
from fastapi import HTTPException, Header, status, Depends

# Placeholder: replace with real token validation and User load
def get_current_user_optional(authorization: str | None = Header(None)):
    """Returns user if valid token present, else None. Do not use for write endpoints."""
    if not authorization:
        return None
    # TODO: validate token, load User from DB
    return None


def require_auth_for_contribute(authorization: str | None = Header(None)):
    """
    Dependency for write endpoints (rate, comment).
    If no valid token → 401 with message that login is required to contribute;
    browse and install remain open.
    """
    if not authorization:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Login required to contribute. Browse & Install remain open.",
        )
    # TODO: validate token, load User, return current_user
    raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token.")


def verify_reviewer(user) -> bool:
    """
    Ensures the reviewer is eligible before committing a rating.
    Returns True if user can post public review; False if rating stays private/pending.
    """
    if not getattr(user, "is_active", True):
        raise HTTPException(status_code=403, detail="Account not verified.")
    if getattr(user, "trust_score", 0) < 5 and not getattr(user, "github_linked", False):
        return False
    return True
