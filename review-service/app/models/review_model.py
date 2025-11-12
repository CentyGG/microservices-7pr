from pydantic import BaseModel
from typing import Optional

class Review:
    def __init__(self, review_id: str, booking_id: str, user_id: str, rating: int, comment: str):
        self.review_id = review_id
        self.booking_id = booking_id
        self.user_id = user_id
        self.rating = rating
        self.comment = comment
        self.status = "pending"  # pending, approved, deleted

    def to_dict(self):
        return {
            "review_id": self.review_id,
            "booking_id": self.booking_id,
            "user_id": self.user_id,
            "rating": self.rating,
            "comment": self.comment,
            "status": self.status
        }