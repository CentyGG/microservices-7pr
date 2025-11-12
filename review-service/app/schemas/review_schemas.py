from pydantic import BaseModel, Field
from typing import Optional

# 6.1 и 6.2 — ReviewCreate и ReviewUpdate
class ReviewCreate(BaseModel):
    booking_id: str
    rating: int = Field(..., ge=1, le=5, description="Rating from 1 to 5")
    comment: str

class ReviewUpdate(BaseModel):
    rating: int = Field(..., ge=1, le=5, description="Rating from 1 to 5")
    comment: str

# 6.1 и 6.2 — ответ на создание/редактирование
class ReviewResponse(BaseModel):
    review_id: str
    booking_id: str
    user_id: str
    rating: int
    comment: str
    status: str  # например: "pending", "approved"

# 6.3 — ответ на одобрение
class ApproveResponse(BaseModel):
    review_id: str
    status: str

# 6.4 — ответ на удаление
class DeleteResponse(BaseModel):
    message: str