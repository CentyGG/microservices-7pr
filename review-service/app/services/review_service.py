from uuid import uuid4
from typing import Dict, Optional
from app.models.review_model import Review

# In-memory storage
_reviews: Dict[str, Review] = {}
_bookings_with_reviews = set()

def get_review(review_id: str) -> Optional[Review]:
    return _reviews.get(review_id)

def create_review(booking_id: str, user_id: str, rating: int, comment: str) -> Review:
    if booking_id in _bookings_with_reviews:
        raise ValueError("Review for this booking already exists")
    review_id = str(uuid4())
    review = Review(review_id, booking_id, user_id, rating, comment)
    _reviews[review_id] = review
    _bookings_with_reviews.add(booking_id)
    return review

def update_review(review_id: str, user_id: str, rating: int, comment: str) -> Review:
    review = _reviews.get(review_id)
    if not review:
        raise ValueError("Review not found")
    if review.user_id != user_id:
        raise PermissionError("Not author")
    review.rating = rating
    review.comment = comment
    review.status = "pending"
    return review

def approve_review(review_id: str) -> Review:
    review = _reviews.get(review_id)
    if not review:
        raise ValueError("Review not found")
    if review.status == "approved":
        raise ValueError("Already approved")
    review.status = "approved"
    return review

def delete_review(review_id: str, user_id: str, is_moderator_or_admin: bool) -> None:
    review = _reviews.get(review_id)
    if not review:
        raise ValueError("Review not found")
    if review.user_id != user_id and not is_moderator_or_admin:
        raise PermissionError("Not allowed")
    del _reviews[review_id]
    _bookings_with_reviews.discard(review.booking_id)