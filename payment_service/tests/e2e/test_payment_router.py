import time
import pytest
import requests
from uuid import UUID

BASE_URL = "http://localhost:8005/api"

@pytest.fixture(scope="module", autouse=True)
def wait_for_server():
    time.sleep(2)

def test_create_and_process_payment():
    booking_id = "33333333-3333-3333-3333-333333333333"
    resp = requests.post(f"{BASE_URL}/payment/", json={
        "booking_id": booking_id,
        "amount": 15000,
        "method": "card"
    })
    assert resp.status_code == 200
    data = resp.json()
    assert data["booking_id"] == booking_id
    assert data["amount"] == 15000
    assert data["status"] == "pending"
    payment_id = data["id"]

    # Обработать платёж
    resp = requests.post(f"{BASE_URL}/payment/{payment_id}/process", json={
        "success": True
    })
    assert resp.status_code == 200
    assert resp.json()["status"] == "succeeded"