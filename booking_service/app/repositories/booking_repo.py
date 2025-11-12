from typing import Dict, Optional
from uuid import uuid4
from app.models.booking_schemas import BookingResponse

_bookings: Dict[str, BookingResponse] = {}

def create_booking(user_id: str) -> BookingResponse:
    booking_id = f"b{len(_bookings) + 1}"
    booking = BookingResponse(
        booking_id=booking_id,
        user_id=user_id,
        status="created"
    )
    _bookings[booking_id] = booking
    return booking

def get_booking(booking_id: str) -> Optional[BookingResponse]:
    return _bookings.get(booking_id)

def update_booking(booking_id: str, **kwargs) -> BookingResponse:
    booking = _bookings[booking_id]
    for key, value in kwargs.items():
        setattr(booking, key, value)
    return booking