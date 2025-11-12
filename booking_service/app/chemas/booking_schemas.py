from pydantic import BaseModel, Field
from typing import List, Optional
from uuid import UUID
from datetime import date

class HotelSelection(BaseModel):
    hotel_id: str 

class DatesSelection(BaseModel):
    check_in: date
    check_out: date

class GuestsSelection(BaseModel):
    guests: int = Field(..., gt=0)

class RoomClassSelection(BaseModel):
    room_class: str  

class ExtrasSelection(BaseModel):
    extras: List[str]

class BookingResponse(BaseModel):
    booking_id: str
    hotel_id: Optional[str] = None
    user_id: str
    status: str
    check_in: Optional[date] = None
    check_out: Optional[date] = None
    guests: Optional[int] = None
    room_class: Optional[str] = None
    extras: Optional[List[str]] = None
    confirmation_code: Optional[str] = None

class EmailResponse(BaseModel):
    message: str