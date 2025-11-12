from pydantic import BaseModel, EmailStr, Field
from typing import Optional
from datetime import date

class RussianPassportCreate(BaseModel):
    series: str = Field(..., pattern=r"^\d{4}$", description="Серия паспорта (4 цифры)")
    number: str = Field(..., pattern=r"^\d{6}$", description="Номер паспорта (6 цифр)")
    issued_by: str
    issue_date: date

class RussianPassportUpdate(RussianPassportCreate):
    pass  

class RussianPassportResponse(BaseModel):
    user_id: str
    series: str
    number: str
    issued_by: str
    issue_date: date
    is_verified: bool

class ForeignPassportCreate(BaseModel):
    passport_number: str
    issue_date: date
    expiry_date: date

class ForeignPassportUpdate(ForeignPassportCreate):
    pass

class ForeignPassportResponse(BaseModel):
    user_id: str
    passport_number: str
    issue_date: date
    expiry_date: date
    is_verified: bool

class EmailUpdate(BaseModel):
    new_email: EmailStr

class EmailResponse(BaseModel):
    email: EmailStr
    email_verified: bool

class PhoneUpdate(BaseModel):
    phone: str = Field(..., pattern=r"^\+7\d{10}$", description="Номер в формате +7XXXXXXXXXX")

class PhoneResponse(BaseModel):
    phone: str
    phone_verified: bool

class NotificationsUpdate(BaseModel):
    enabled: bool

class NotificationsResponse(BaseModel):
    email_notifications_enabled: bool