import pytest
from uuid import UUID
from app.services.payment_service import PaymentService
from app.models.payment import PaymentStatuses, PaymentMethod

@pytest.fixture
def payment_service():
    return PaymentService()

def test_create_payment(payment_service):
    booking_id = UUID(int=1)
    payment = payment_service.create_payment(booking_id, 10000, PaymentMethod.SBP)
    assert payment.booking_id == booking_id
    assert payment.amount == 10000
    assert payment.status == PaymentStatuses.PENDING

def test_process_payment_success(payment_service):
    booking_id = UUID(int=1)
    payment = payment_service.create_payment(booking_id, 10000, PaymentMethod.CARD)
    processed = payment_service.process_payment(payment.id, success=True)
    assert processed.status == PaymentStatuses.SUCCEEDED

def test_process_payment_failure(payment_service):
    booking_id = UUID(int=1)
    payment = payment_service.create_payment(booking_id, 10000, PaymentMethod.CARD)
    processed = payment_service.process_payment(payment.id, success=False, error_message="Card declined")
    assert processed.status == PaymentStatuses.FAILED
    assert processed.error_message == "Card declined"