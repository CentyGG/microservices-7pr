import pytest
from uuid import UUID
from app.models.booking import Booking, BookingStatuses

def test_booking_creation():
    booking_id = UUID('12345678-1234-5678-1234-567812345678')
    user_id = UUID('87654321-4321-8765-4321-876543218765')
    booking = Booking(
        id=booking_id,
        user_id=user_id,
        status=BookingStatuses.CREATED
    )
    assert booking.id == booking_id
    assert booking.user_id == user_id
    assert booking.status == BookingStatuses.CREATED
    assert booking.hotel_id is None

def test_booking_with_hotel():
    booking = Booking(
        id=UUID(int=1),
        user_id=UUID(int=2),
        hotel_id=UUID(int=3),
        status=BookingStatuses.HOTEL_SELECTED
    )
    assert booking.hotel_id == UUID(int=3)
    assert booking.status == BookingStatuses.HOTEL_SELECTED