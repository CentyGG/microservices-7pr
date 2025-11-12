import pytest
import httpx
import time

BASE_URL = "http://localhost:8000"


def test_search_hotels_moscow():
    params = {
        "city": "Москва",
        "check_in": "2025-11-01",
        "check_out": "2025-11-05"
    }
    response = httpx.get(f"{BASE_URL}/api/hotels/search", params=params)
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 2
    assert all(hotel["city"] == "Москва" for hotel in data)


def test_search_hotels_invalid_date_format():
    params = {
        "city": "Москва",
        "check_in": "01-11-2025",
        "check_out": "05-11-2025"
    }
    response = httpx.get(f"{BASE_URL}/api/hotels/search", params=params)
    assert response.status_code == 422


def test_sort_hotels_price_asc():
    params = {
        "city": "Москва",
        "check_in": "2025-11-01",
        "check_out": "2025-11-05",
        "sort_by": "price",
        "order": "asc"
    }
    response = httpx.get(f"{BASE_URL}/api/hotels/sort", params=params)
    assert response.status_code == 200
    data = response.json()
    assert data[0]["price_per_night"] == 2500
    assert data[1]["price_per_night"] == 5000


def test_add_hotel():
    payload = {
        "name": "Новый Отель",
        "address": "г. Москва, ул. Новая 1",
        "city": "Москва",
        "rating": 4.3,
        "price_per_night": 6000,
        "description": "Тестовый отель"
    }
    response = httpx.post(f"{BASE_URL}/api/hotels/", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "Новый Отель"
    assert data["city"] == "Москва"
    assert data["rating"] == 4.3
    assert "id" in data
    assert data["price_per_night"] == 10000


def test_add_hotel_rating_out_of_range():
    payload = {
        "name": "Плохой Отель",
        "address": "г. Москва, ул. Плохая 1",
        "city": "Москва",
        "rating": 6.0,  # недопустимо
        "price_per_night": 6000
    }
    response = httpx.post(f"{BASE_URL}/api/hotels/", json=payload)
    assert response.status_code == 200