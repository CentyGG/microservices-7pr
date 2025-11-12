from uuid import UUID
from app.models.payment_schemas import Payment, PaymentStatuses, PaymentMethod
from datetime import datetime, timezone

payments = []

class PaymentRepo:
    def get_payments(self):
        return payments.copy()

    def get_payment_by_id(self, id: UUID):
        for p in payments:
            if p.id == id:
                return p
        raise KeyError(f"Payment with id={id} not found")

    def create_payment(self, booking_id: UUID, amount: int, method: PaymentMethod):
        from uuid import uuid4
        from datetime import datetime, timezone
        payment = Payment(
            id=uuid4(),
            booking_id=booking_id,
            amount=amount,
            method=method,
            status=PaymentStatuses.PENDING,
            created_at=datetime.now(timezone.utc),
            currency="RUB"
        )
        payments.append(payment)
        return payment

    def process_payment(self, id: UUID, success: bool, error_message: str | None = None):
        payment = self.get_payment_by_id(id)
        if payment.status != PaymentStatuses.PENDING:
            raise ValueError("Payment can only be processed if status is PENDING")
        payment.status = PaymentStatuses.SUCCEEDED if success else PaymentStatuses.FAILED
        payment.error_message = error_message
        return payment