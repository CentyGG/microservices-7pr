from fastapi import APIRouter, Depends, HTTPException, Header
from jose import jwt, JWTError
from typing import Dict, Any
from app.schemas.review_schemas import (
    ReviewCreate,
    ReviewUpdate,
    ReviewResponse,
    ApproveResponse,
    DeleteResponse
)
from app.services.review_service import (
    create_review,
    update_review,
    approve_review,
    delete_review
)
from app.settings import settings

router = APIRouter(prefix="/api/reviews", tags=["Reviews"])

def get_current_user(token: str = Header(alias="Authorization")) -> Dict[str, Any]:
    if not token or not token.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Unauthorized")
    token = token[7:]
    try:
        payload = jwt.decode(token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
        user_id: str = payload.get("sub")
        if user_id is None:
            raise JWTError()
        # Извлекаем роль из токена (для approve)
        role = payload.get("role", "USER")
        return {"user_id": user_id, "role": role}
    except JWTError:
        raise HTTPException(status_code=401, detail="Invalid token")

@router.post("/", response_model=ReviewResponse)
def create_new_review(
    data: ReviewCreate,
    user: dict = Depends(get_current_user)
):
    try:
        # Передаём отдельные аргументы (соответствует ТЗ)
        review = create_review(
            booking_id=data.booking_id,
            user_id=user["user_id"],
            rating=data.rating,
            comment=data.comment
        )
        return review.to_dict()
    except ValueError as e:
        if "already exists" in str(e):
            raise HTTPException(status_code=409, detail=str(e))
        elif "Booking not found" in str(e):
            raise HTTPException(status_code=404, detail=str(e))
        raise HTTPException(status_code=422, detail=str(e))

@router.put("/{review_id}", response_model=ReviewResponse)
def update_exiting_review(
    review_id: str,
    data: ReviewUpdate,
    user: dict = Depends(get_current_user)
):
    try:
        review = update_review(
            review_id=review_id,
            user_id=user["user_id"],
            rating=data.rating,
            comment=data.comment
        )
        return review.to_dict()
    except ValueError:
        raise HTTPException(status_code=404, detail="Review not found")
    except PermissionError:
        raise HTTPException(status_code=403, detail="Forbidden")

@router.post("/{review_id}/approve", response_model=ApproveResponse)
def approve_review(
    review_id: str,
    user: dict = Depends(get_current_user)
):
    if user["role"] not in ("MODERATOR", "ADMIN"):
        raise HTTPException(status_code=403, detail="Forbidden")
    try:
        review = approve_review(review_id)
        return {"review_id": review.review_id, "status": review.status}
    except ValueError as e:
        if "already approved" in str(e):
            raise HTTPException(status_code=409, detail=str(e))
        raise HTTPException(status_code=404, detail="Review not found")

@router.delete("/{review_id}", response_model=DeleteResponse)
def delete_review(
    review_id: str,
    user: dict = Depends(get_current_user)
):
    is_mod_admin = user["role"] in ("MODERATOR", "ADMIN")
    try:
        delete_review(review_id, user["user_id"], is_mod_admin)
        return {"message": f"Review {review_id} deleted successfully"}
    except ValueError:
        raise HTTPException(status_code=404, detail="Review not found")
    except PermissionError:
        raise HTTPException(status_code=403, detail="Forbidden")