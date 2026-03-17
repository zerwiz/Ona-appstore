"""
ONA Appstore – Pydantic schemas for API request/response.
"""
from pydantic import BaseModel, Field
from typing import Optional


class ReviewCreate(BaseModel):
    """Body for POST /products/{product_id}/rate. Auth required."""
    stars: int = Field(..., ge=1, le=5, description="1-5 star rating")
    comment: Optional[str] = None


class ProductOut(BaseModel):
    """Product as returned by API. Includes aggregate rating and VCS for Help Code."""
    id: str
    name: str
    slug: str
    version: str
    category: Optional[str] = None
    aggregate_rating: float = 0.0
    vcs_url: Optional[str] = None  # For "Contribute on GitHub" / Help Code
    # compatibility, manifest_url, etc. as needed
    class Config:
        from_attributes = True
