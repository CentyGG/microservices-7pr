from datetime import datetime
from typing import List, Literal
from app.models.hotel_model import Hotel


HOTELS: List[Hotel] = [
    Hotel(id="h1", name="Отель Москва", address="г. Москва, Тверская 1", city="Москва", rating=4.5,
          price_per_night=5000),
    Hotel(id="h2", name="Эконом Отель", address="г. Москва, ул. Ленина 10", city="Москва", rating=3.8,
          price_per_night=2500),
    Hotel(id="h3", name="Гранд Отель", address="г. Санкт-Петербург, Невский пр. 10", city="Санкт-Петербург", rating=4.8,
          price_per_night=7500),
    Hotel(id="h4", name="Парк Инн", address="г. Казань, Баумана 25", city="Казань", rating=4.2, price_per_night=4200),
]


def validate_dates(check_in: str, check_out: str):
    try:
        in_date = datetime.strptime(check_in, "%Y-%m-%d")
        out_date = datetime.strptime(check_out, "%Y-%m-%d")
    except ValueError:
        raise ValueError("Dates must be in YYYY-MM-DD format")
    if in_date > out_date:
        raise ValueError("check_in must be <= check_out")


def search_hotels(city: str, check_in: str, check_out: str, guests: int = None) -> List[Hotel]:
    validate_dates(check_in, check_out)
    return [h for h in HOTELS if h.city == city]


def sort_hotels(
        city: str,
        check_in: str,
        check_out: str,
        sort_by: Literal["price", "rating", "name"],
        order: Literal["asc", "desc"],
        guests: int = None
) -> List[Hotel]:
    validate_dates(check_in, check_out)
    hotels = search_hotels(city, check_in, check_out, guests)

    reverse = (order == "desc")
    if sort_by == "price":
        hotels.sort(key=lambda h: h.price_per_night, reverse=reverse)
    elif sort_by == "rating":
        hotels.sort(key=lambda h: h.rating, reverse=reverse)
    elif sort_by == "name":
        hotels.sort(key=lambda h: h.name.lower(), reverse=reverse)

    return hotels