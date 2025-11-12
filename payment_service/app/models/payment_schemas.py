from pydantic import BaseModel, Field
from typing import Optional

class PaymentMethodSelection(BaseModel):
    payment_method: str = Field(..., pattern=r"^(card|sbp|paypal)$")

class CardPaymentData(BaseModel):
    card_number: str
    cvv: str = Field(..., min_length=3, max_length=4)
    expiry: str 

class PaymentResponse(BaseModel):
    booking_id: str
    payment_method: str
    status: str
    amount: Optional[int] = None
    currency: Optional[str] = "RUB"