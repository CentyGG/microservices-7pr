from typing import Optional, Dict
from app.models.payment_schemas import CardPaymentData

_payments = {}

def process_payment(booking_id: str, card_data: Optional[CardPaymentData] = None) -> Dict:
    # 🔸 ЗАГЛУШКА: не проверяем бронь, не вызываем booking-service

    if card_data:
        # Простая валидация карты
        if len(card_data.card_number.replace(" ", "")) != 16:
            raise ValueError("Invalid card number")
        if not card_data.cvv.isdigit() or len(card_data.cvv) not in (3, 4):
            raise ValueError("Invalid CVV")

    return {
        "payment_id": f"p_{booking_id}",
        "booking_id": booking_id,
        "status": "succeeded",
        "amount": 20000,
        "currency": "RUB"
    }
