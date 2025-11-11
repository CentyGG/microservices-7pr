from pydantic import BaseModel
from typing import Optional
from uuid import uuid4
class HotelCreate(BaseModel):
    name: str
    address: str
    city: str
    rating: float
    price_per_night: int
    description: Optional[str] = None
class Hotel(BaseModel):
    id: str
    name: str
    address: str
    city: str
    rating: float
    price_per_night: int
    description: Optional[str] = None