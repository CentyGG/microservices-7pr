from datetime import date
from typing import List
from app.repositories.booking_repo import create_booking, get_booking, update_booking
from app.chemas.booking_schemas import BookingResponse
from app.chemas.booking_schemas import Booking
_bookings: dict[str, Booking] = {}

VALID_ROOM_CLASSES = {"standard", "comfort", "luxury"}
VALID_EXTRAS = {"breakfast", "parking", "wifi"}

def validate_booking_owner(booking_id: str, user_id: str):
    booking = get_booking(booking_id)
    if not booking:
        raise ValueError("Booking not found")
    if booking.user_id != user_id:
        raise PermissionError("Not your booking")

def select_hotel(booking_id: str, user_id: str, hotel_id: str) -> BookingResponse:
    validate_booking_owner(booking_id, user_id)
    booking = get_booking(booking_id)
    if booking.status != "created":
        raise ValueError("Booking must be in 'created' state")
    return update_booking(booking_id, hotel_id=hotel_id, status="hotel_selected")

def select_dates(booking_id: str, user_id: str, check_in: date, check_out: date) -> BookingResponse:
    validate_booking_owner(booking_id, user_id)
    booking = get_booking(booking_id)
    if booking.status != "hotel_selected":
        raise ValueError("Hotel must be selected first")
    if check_in >= check_out:
        raise ValueError("check_in must be < check_out")
    return update_booking(booking_id, check_in=check_in, check_out=check_out, status="dates_selected")

def select_guests(booking_id: str, user_id: str, guests: int) -> BookingResponse:
    validate_booking_owner(booking_id, user_id)
    booking = get_booking(booking_id)
    if booking.status != "dates_selected":
        raise ValueError("Dates must be selected first")
    if guests <= 0:
        raise ValueError("guests must be > 0")
    return update_booking(booking_id, guests=guests, status="guests_selected")

def select_room_class(booking_id: str, user_id: str, room_class: str) -> BookingResponse:
    validate_booking_owner(booking_id, user_id)
    if room_class not in VALID_ROOM_CLASSES:
        raise ValueError("Invalid room_class")
    booking = get_booking(booking_id)
    if booking.status != "guests_selected":
        raise ValueError("Guests must be selected first")
    return update_booking(booking_id, room_class=room_class, status="room_class_selected")
def get_booking_by_id(booking_id: str) -> Booking:
    booking = _bookings.get(booking_id)
    if not booking:
        raise KeyError(f"Booking with id={booking_id} not found")
    return booking
def select_extras(booking_id: str, user_id: str, extras: List[str]) -> BookingResponse:
    validate_booking_owner(booking_id, user_id)
    if not set(extras).issubset(VALID_EXTRAS):
        raise ValueError("Invalid extras")
    booking = get_booking(booking_id)
    if booking.status != "room_class_selected":
        raise ValueError("Room class must be selected first")
    return update_booking(booking_id, extras=extras, status="extras_selected")

def confirm_booking(booking_id: str, user_id: str) -> BookingResponse:
    validate_booking_owner(booking_id, user_id)
    booking = get_booking(booking_id)
    if booking.status != "extras_selected":
        raise ValueError("All steps must be completed")
    if booking.status == "confirmed":
        raise ValueError("Already confirmed")
    confirmation_code = f"CONF_{booking.booking_id.upper()}"
    return update_booking(booking_id, status="confirmed", confirmation_code=confirmation_code)

def send_email(booking_id: str, user_id: str) -> str:
    validate_booking_owner(booking_id, user_id)
    booking = get_booking(booking_id)
    if booking.status != "confirmed":
        raise ValueError("Booking must be confirmed")
    # Здесь — интеграция с почтовым сервисом (заглушка)
    return f"Confirmation email sent to user_{user_id}@example.com"