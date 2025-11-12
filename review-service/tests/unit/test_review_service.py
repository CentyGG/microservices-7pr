import pytest
from app.services.review_service import (
    create_review,
    update_review,
    approve_review,
    delete_review,
    _reviews,
    _bookings_with_reviews
)

@pytest.fixture(autouse=True)
def clear_db():
    _reviews.clear()
    _bookings_with_reviews.clear()

def test_create_review():
    review = create_review("b1", "u1", 5, "Great!")
    assert review.review_id is not None
    assert review.booking_id == "b1"
    assert review.user_id == "u1"
    assert review.rating == 5
    assert review.status == "pending"

def test_create_duplicate_review_same_booking():
    create_review("b1", "u1", 5, "First")
    with pytest.raises(ValueError, match="Review for this booking already exists"):
        create_review("b1", "u2", 4, "Second")

def test_update_review():
    review = create_review("b2", "u2", 3, "OK")
    updated = update_review(review.review_id, "u2", 4, "Better")
    assert updated.rating == 4
    assert updated.comment == "Better"
    assert updated.status == "pending"

def test_update_review_by_non_owner():
    review = create_review("b3", "u3", 2, "Bad")
    with pytest.raises(PermissionError):
        update_review(review.review_id, "u4", 5, "Fake")

def test_approve_review():
    review = create_review("b4", "u4", 5, "Excellent")
    approved = approve_review(review.review_id)
    assert approved.status == "approved"

def test_delete_review_by_owner():
    review = create_review("b5", "u5", 4, "Fine")
    delete_review(review.review_id, "u5", False)
    assert review.review_id not in _reviews

def test_delete_review_by_moderator():
    review = create_review("b6", "u6", 3, "Meh")
    delete_review(review.review_id, "mod", True)
    assert review.review_id not in _reviews