import pytest
from uuid import UUID
from datetime import datetime
from app.services.booking_service import BookingService
from app.models.booking import BookingStatuses

@pytest.fixture
def booking_service():
    return BookingService()

def test_create_booking(booking_service):
    user_id = UUID(int=1)
    booking = booking_service.create_booking(user_id)
    assert booking.user_id == user_id
    assert booking.status == BookingStatuses.CREATED

def test_select_hotel(booking_service):
    user_id = UUID(int=1)
    booking = booking_service.create_booking(user_id)
    hotel_id = UUID(int=2)
    updated = booking_service.select_hotel(booking.id, hotel_id)
    assert updated.hotel_id == hotel_id
    assert updated.status == BookingStatuses.HOTEL_SELECTED

def test_select_dates_after_hotel(booking_service):
    user_id = UUID(int=1)
    booking = booking_service.create_booking(user_id)
    booking = booking_service.select_hotel(booking.id, UUID(int=2))
    check_in = datetime(2025, 11, 1)
    check_out = datetime(2025, 11, 5)
    updated = booking_service.select_dates(booking.id, check_in, check_out)
    assert updated.check_in == check_in
    assert updated.check_out == check_out
    assert updated.status == BookingStatuses.DATES_SELECTED

def test_cannot_select_dates_before_hotel(booking_service):
    user_id = UUID(int=1)
    booking = booking_service.create_booking(user_id)
    with pytest.raises(ValueError):
        booking_service.select_dates(booking.id, datetime(2025, 11, 1), datetime(2025, 11, 5))