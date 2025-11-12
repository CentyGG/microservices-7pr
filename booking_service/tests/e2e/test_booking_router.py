import time
import pytest
import requests
from uuid import UUID

BASE_URL = "http://localhost:8004/api"

@pytest.fixture(scope="module", autouse=True)
def wait_for_server():
    # Ждём, пока сервер запустится (в реальном CI — через health check)
    time.sleep(2)

def test_create_booking():
    user_id = "11111111-1111-1111-1111-111111111111"
    resp = requests.post(f"{BASE_URL}/booking/", json={"user_id": user_id})
    assert resp.status_code == 200
    data = resp.json()
    assert data["user_id"] == user_id
    assert data["status"] == "created"
    booking_id = data["id"]

    # Выбрать отель
    hotel_id = "22222222-2222-2222-2222-222222222222"
    resp = requests.put(f"{BASE_URL}/booking/{booking_id}/hotel", json={"hotel_id": hotel_id})
    assert resp.status_code == 200
    assert resp.json()["hotel_id"] == hotel_id
    assert resp.json()["status"] == "hotel_selected"