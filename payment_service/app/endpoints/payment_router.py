from fastapi import APIRouter, Depends, HTTPException, Header, Body
from jose import jwt, JWTError
from typing import Optional
from app.models.payment_schemas import *
from app.services.payment_service import *
from app.settings import settings

router = APIRouter(prefix="/api/payments", tags=["Payments"])

def get_current_user(token: str = Header(alias="Authorization")):
    if not token or not token.startswith("Bearer "):
        raise HTTPException(401, "Unauthorized")
    try:
        payload = jwt.decode(token[7:], settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
        return payload.get("sub")  
    except JWTError:
        raise HTTPException(401, "Invalid token")

@router.put("/{booking_id}/method", response_model=PaymentResponse)
def select_payment_method_endpoint(
    booking_id: str,
     PaymentMethodSelection,
    user_id: str = Depends(get_current_user)
):
    return select_payment_method(booking_id, data)

@router.post("/{booking_id}/process", response_model=dict)
def process_payment_endpoint(
    booking_id: str,
    card_data: Optional[CardPaymentData] = Body(None),
    user_id: str = Depends(get_current_user)
):
    try:
        return process_payment(booking_id, card_data)
    except ValueError as e:
        if "not found" in str(e):
            raise HTTPException(404, str(e))
        elif "must be selected" in str(e):
            raise HTTPException(400, str(e))
        elif "declined" in str(e):
            raise HTTPException(402, "Payment declined")
        else:
            raise HTTPException(422, str(e))