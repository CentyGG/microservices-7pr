import pytest
from datetime import datetime
import app.models.hotel_model
from app.services.hotel_catalog_service import search_hotels, validate_dates, sort_hotels


def test_validate_dates_valid():
    validate_dates("2025-11-01", "2025-11-05")  # не должно быть исключения


def test_validate_dates_invalid_format():
    with pytest.raises(ValueError, match="YYYY-MM-DD format"):
        validate_dates("01-11-2025", "05-11-2025")


def test_validate_dates_check_in_after_check_out():
    with pytest.raises(ValueError, match="check_in must be <= check_out"):
        validate_dates("2025-11-10", "2025-11-05")


def test_search_hotels_moscow():
    result = search_hotels("Москва", "2025-11-01", "2025-11-05")
    assert len(result) == 2
    assert all(h.city == "Москва" for h in result)
    assert {h.name for h in result} == {"Отель Москва", "Эконом Отель"}


def test_search_hotels_nonexistent_city():
    result = search_hotels("Новосибирск", "2025-11-01", "2025-11-05")
    assert result == []


def test_sort_hotels_price_asc():
    result = sort_hotels("Москва", "2025-11-01", "2025-11-05", "price", "asc")
    assert len(result) == 2
    assert result[0].price_per_night == 2500  # Эконом Отель
    assert result[1].price_per_night == 5000  # Отель Москва


def test_sort_hotels_rating_desc():
    result = sort_hotels("Москва", "2025-11-01", "2025-11-05", "rating", "desc")
    assert result[0].rating == 4.5
    assert result[1].rating == 3.8


def test_sort_hotels_name_asc():
    result = sort_hotels("Москва", "2025-11-01", "2025-11-05", "name", "asc")
    assert result[0].name == "Отель Москва"
    assert result[1].name == "Эконом Отель"


def test_sort_hotels_nonexistent_city():
    result = sort_hotels("Казань", "2025-11-01", "2025-11-05", "price", "asc")
    assert len(result) == 1
    assert result[0].name == "Парк Инн"