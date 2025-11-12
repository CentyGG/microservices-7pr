from fastapi import APIRouter, Depends, HTTPException, Header
from jose import jwt, JWTError
from typing import Dict, Any
from app.chemas.booking_schemas import ( 
    HotelSelection,
    DatesSelection,
    GuestsSelection,
    RoomClassSelection,
    ExtrasSelection,
    BookingResponse,
    EmailResponse
)
from app.services.booking_service import (
    create_booking,
    select_hotel,
    select_dates,
    select_guests,
    select_room_class,
    select_extras,
    confirm_booking,
    send_email,
    get_booking_by_id 
)
from app.settings import settings

router = APIRouter(prefix="/api/bookings", tags=["Booking"])

def get_current_user(token: str = Header(alias="Authorization")) -> Dict[str, Any]:
    if not token or not token.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Unauthorized")
    token = token[7:]
    try:
        payload = jwt.decode(token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
        user_id: str = payload.get("sub")
        if user_id is None:
            raise JWTError()
        return {"user_id": user_id}
    except JWTError:
        raise HTTPException(status_code=401, detail="Invalid token")

@router.get("/{booking_id}", response_model=BookingResponse)
async def get_booking(booking_id: str, user: dict = Depends(get_current_user)):
    booking = get_booking_by_id(booking_id)
    if not booking or booking.user_id != user["user_id"]:
        raise HTTPException(status_code=404, detail="Booking not found")
    return booking.to_dict()

@router.post("/hotel", response_model=BookingResponse)
def select_hotel_endpoint(
    data: HotelSelection,
    user: dict = Depends(get_current_user)
):
    booking = create_booking(user["user_id"])
    updated_booking = select_hotel(booking.booking_id, user["user_id"], data.hotel_id)
    return updated_booking.to_dict()  # ✅ Возвращаем dict

@router.put("/{booking_id}/dates", response_model=BookingResponse)
def select_dates_endpoint(
    booking_id: str,
    data: DatesSelection,
    user: dict = Depends(get_current_user)
):
    booking = select_dates(booking_id, user["user_id"], data.check_in, data.check_out)
    return booking.to_dict()

@router.put("/{booking_id}/guests", response_model=BookingResponse)
def select_guests_endpoint(
    booking_id: str,
    data: GuestsSelection,
    user: dict = Depends(get_current_user)
):
    booking = select_guests(booking_id, user["user_id"], data.guests)
    return booking.to_dict()

@router.put("/{booking_id}/room-class", response_model=BookingResponse)
def select_room_class_endpoint(
    booking_id: str,
    data: RoomClassSelection,
    user: dict = Depends(get_current_user)
):
    booking = select_room_class(booking_id, user["user_id"], data.room_class)
    return booking.to_dict()

@router.put("/{booking_id}/extras", response_model=BookingResponse)
def select_extras_endpoint(
    booking_id: str,
    data: ExtrasSelection,
    user: dict = Depends(get_current_user)
):
    booking = select_extras(booking_id, user["user_id"], data.extras)
    return booking.to_dict()

@router.post("/{booking_id}/confirm", response_model=BookingResponse)
def confirm_booking_endpoint(
    booking_id: str,
    user: dict = Depends(get_current_user)
):
    booking = confirm_booking(booking_id, user["user_id"])
    return booking.to_dict()

@router.post("/{booking_id}/email", response_model=EmailResponse)
def send_email_endpoint(
    booking_id: str,
    user: dict = Depends(get_current_user)
):
    message = send_email(booking_id, user["user_id"])
    return EmailResponse(message=message)