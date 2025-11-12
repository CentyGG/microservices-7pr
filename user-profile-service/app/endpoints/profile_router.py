from fastapi import APIRouter, Depends, HTTPException, Header
from jose import jwt, JWTError
from typing import Dict, Any
from app.schemas.profile_schemas import (
    RussianPassportCreate,
    RussianPassportUpdate,
    ForeignPassportCreate,
    ForeignPassportUpdate,
    EmailUpdate,
    PhoneUpdate,
    NotificationsUpdate,
    RussianPassportResponse,
    ForeignPassportResponse,
    EmailResponse,
    PhoneResponse,
    NotificationsResponse
)
from app.services.profile_service import (
    add_russian_passport,
    update_russian_passport,
    add_foreign_passport,
    update_foreign_passport,
    update_email,
    update_phone,
    update_notifications
)
from app.settings import settings

router = APIRouter(prefix="/api/profile", tags=["Profile"])

def get_current_user(token: str = Header(alias="Authorization")) -> Dict[str, Any]:
    if not token or not token.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Unauthorized")
    try:
        payload = jwt.decode(token[7:], settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
        user_id = payload.get("sub")
        if not user_id:
            raise JWTError()
        return {"user_id": user_id}
    except JWTError:
        raise HTTPException(status_code=401, detail="Invalid token")

@router.post("/passport/russian", response_model=RussianPassportResponse)
def add_russian_passport_endpoint(
    data: RussianPassportCreate,
    user: dict = Depends(get_current_user)
):
    try:
        passport = add_russian_passport(user["user_id"], data)
        return RussianPassportResponse(user_id=user["user_id"], **passport)
    except ValueError as e:
        if "already exists" in str(e):
            raise HTTPException(status_code=409, detail=str(e))
        raise HTTPException(status_code=422, detail=str(e))

@router.put("/passport/russian", response_model=RussianPassportResponse)
def update_russian_passport_endpoint(
    data: RussianPassportUpdate,
    user: dict = Depends(get_current_user)
):
    try:
        passport = update_russian_passport(user["user_id"], data)
        return RussianPassportResponse(user_id=user["user_id"], **passport)
    except ValueError as e:
        if "not found" in str(e):
            raise HTTPException(status_code=404, detail=str(e))
        raise HTTPException(status_code=422, detail=str(e))

@router.post("/passport/foreign", response_model=ForeignPassportResponse)
def add_foreign_passport_endpoint(
    data: ForeignPassportCreate,
    user: dict = Depends(get_current_user)
):
    try:
        passport = add_foreign_passport(user["user_id"], data)
        return ForeignPassportResponse(user_id=user["user_id"], **passport)
    except ValueError as e:
        if "already exists" in str(e):
            raise HTTPException(status_code=409, detail=str(e))
        elif "after expiry" in str(e):
            raise HTTPException(status_code=422, detail=str(e))
        raise HTTPException(status_code=422, detail=str(e))

@router.put("/passport/foreign", response_model=ForeignPassportResponse)
def update_foreign_passport_endpoint(
    data: ForeignPassportUpdate,
    user: dict = Depends(get_current_user)
):
    try:
        passport = update_foreign_passport(user["user_id"], data)
        return ForeignPassportResponse(user_id=user["user_id"], **passport)
    except ValueError as e:
        if "not found" in str(e):
            raise HTTPException(status_code=404, detail=str(e))
        elif "after expiry" in str(e):
            raise HTTPException(status_code=422, detail=str(e))
        raise HTTPException(status_code=422, detail=str(e))

@router.put("/email", response_model=EmailResponse)
def update_email_endpoint(
    data: EmailUpdate,
    user: dict = Depends(get_current_user)
):
    try:
        email = update_email(user["user_id"], data.new_email)
        return EmailResponse(email=email, email_verified=False)
    except ValueError as e:
        if "Email already used" in str(e):
            raise HTTPException(status_code=409, detail=str(e))
        raise HTTPException(status_code=422, detail=str(e))

@router.put("/phone", response_model=PhoneResponse)
def update_phone_endpoint(
    data: PhoneUpdate,
    user: dict = Depends(get_current_user)
):
    try:
        phone = update_phone(user["user_id"], data.phone)
        return PhoneResponse(phone=phone, phone_verified=False)
    except ValueError as e:
        if "Phone already used" in str(e):
            raise HTTPException(status_code=409, detail=str(e))
        raise HTTPException(status_code=422, detail=str(e))

@router.patch("/notifications/email", response_model=NotificationsResponse)
def update_notifications_endpoint(
    data: NotificationsUpdate,
    user: dict = Depends(get_current_user)
):
    enabled = update_notifications(user["user_id"], data.enabled)
    return NotificationsResponse(email_notifications_enabled=enabled)