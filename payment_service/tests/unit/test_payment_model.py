import pytest
from uuid import UUID
from datetime import datetime, timezone
from app.models.payment import Payment, PaymentStatuses, PaymentMethod

def test_payment_creation():
    payment = Payment(
        id=UUID(int=1),
        booking_id=UUID(int=2),
        amount=5000,
        method=PaymentMethod.CARD,
        status=PaymentStatuses.PENDING,
        created_at=datetime.now(timezone.utc)
    )
    assert payment.amount == 5000
    assert payment.method == PaymentMethod.CARD
    assert payment.status == PaymentStatuses.PENDING