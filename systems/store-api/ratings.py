"""
ONA Appstore – Rating logic: Noble rating (last 50 verified) and weighted (contributors 2×).
"""
from sqlalchemy.orm import Session

# Review model from database: id, user_id, product_id, rating (stars), comment, is_verified, is_contributor, created_at


def calculate_noble_rating(db: Session, product_id: str, review_model) -> float:
    """
    Average star rating from the 50 most recent verified community reviews.
    """
    recent = (
        db.query(review_model.rating)
        .filter(review_model.product_id == product_id, review_model.is_verified == True)
        .order_by(review_model.created_at.desc())
        .limit(50)
        .all()
    )
    if not recent:
        return 0.0
    total = sum(r[0] for r in recent)  # query returns (rating,) tuples
    return round(total / len(recent), 1)


def calculate_weighted_rating(reviews) -> float:
    """
    Contributors' votes count 2×; others 1×.
    reviews: list of objects with .stars (or .rating) and .is_contributor.
    """
    weighted_sum = 0.0
    total_weight = 0
    for r in reviews:
        weight = 2 if getattr(r, "is_contributor", False) else 1
        stars = getattr(r, "stars", None) or getattr(r, "rating", 0)
        weighted_sum += stars * weight
        total_weight += weight
    return round(weighted_sum / total_weight, 1) if total_weight > 0 else 0.0
