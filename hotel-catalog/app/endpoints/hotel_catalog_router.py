from random import random
from uuid import uuid4

from fastapi import APIRouter, Query, HTTPException
from typing import Literal, Optional
from app.services.hotel_catalog_service import search_hotels, sort_hotels
from app.models.hotel_model import Hotel, HotelCreate

hotel_router = APIRouter(prefix="/api/hotels", tags=["Hotels"])

@hotel_router.get("/search", response_model=list[Hotel])
def search(
    city: str = Query(..., description="Название города"),
    check_in: str = Query(..., description="Дата заезда в формате YYYY-MM-DD"),
    check_out: str = Query(..., description="Дата выезда в формате YYYY-MM-DD"),
    guests: Optional[int] = Query(None, description="Количество гостей")
):
    try:
        return search_hotels(city, check_in, check_out, guests)
    except ValueError as e:
        raise HTTPException(status_code=422, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail="Internal error")


@hotel_router.get("/sort", response_model=list[Hotel])
def sort(
    city: str = Query(...),
    check_in: str = Query(...),
    check_out: str = Query(...),
    sort_by: Literal["price", "rating", "name"] = Query(...),
    order: Literal["asc", "desc"] = Query("asc"),
    guests: Optional[int] = Query(None)
):
    try:
        return sort_hotels(city, check_in, check_out, sort_by, order, guests)
    except ValueError as e:
        if "format" in str(e) or "must be <=" in str(e):
            raise HTTPException(status_code=422, detail=str(e))
        else:
            raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail="Internal error")


@hotel_router.post("/", response_model=Hotel)
def add_hotel(hotel_data: HotelCreate):
    price_per_night = 10000
    new_id = str(uuid4())[:8]
    return Hotel(
        id=new_id,
        name=hotel_data.name,
        address=hotel_data.address,
        city=hotel_data.city,
        rating=hotel_data.rating,
        price_per_night=price_per_night,
        description=hotel_data.description
    )