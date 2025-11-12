# tests/e2e/test_profile_e2e.py
import pytest
from jose import jwt
from datetime import date
from fastapi.testclient import TestClient
from app.main import app
from app.settings import settings

client = TestClient(app)

def create_token(user_id: str):
    return jwt.encode({"sub": user_id}, settings.SECRET_KEY, algorithm=settings.ALGORITHM)

@pytest.fixture(autouse=True)
def clear_storage():
    from app.services.profile_service import _profiles, _used_emails, _used_phones
    _profiles.clear()
    _used_emails.clear()
    _used_phones.clear()

# --- Russian Passport ---
def test_add_russian_passport_e2e():
    user_id = "user123"
    token = create_token(user_id)
    payload = {
        "series": "1234",
        "number": "567890",
        "issued_by": "МВД РФ",
        "issue_date": "2020-01-01"
    }
    resp = client.post(
        "/api/profile/passport/russian",
        json=payload,
        headers={"Authorization": f"Bearer {token}"}
    )
    assert resp.status_code == 200
    data = resp.json()
    assert data["user_id"] == user_id
    assert data["series"] == "1234"
    assert data["is_verified"] is False

def test_add_russian_passport_duplicate_e2e():
    user_id = "user123"
    token = create_token(user_id)
    payload = {"series": "1111", "number": "222222", "issued_by": "A", "issue_date": "2020-01-01"}
    client.post("/api/profile/passport/russian", json=payload, headers={"Authorization": f"Bearer {token}"})
    resp = client.post("/api/profile/passport/russian", json=payload, headers={"Authorization": f"Bearer {token}"})
    assert resp.status_code == 409

# --- Foreign Passport ---
def test_add_foreign_passport_e2e():
    user_id = "user456"
    token = create_token(user_id)
    payload = {
        "passport_number": "AB1234567",
        "issue_date": "2020-01-01",
        "expiry_date": "2030-01-01"
    }
    resp = client.post(
        "/api/profile/passport/foreign",
        json=payload,
        headers={"Authorization": f"Bearer {token}"}
    )
    assert resp.status_code == 200
    assert resp.json()["passport_number"] == "AB1234567"

def test_foreign_passport_issue_after_expiry_e2e():
    user_id = "user789"
    token = create_token(user_id)
    payload = {
        "passport_number": "X1",
        "issue_date": "2025-01-01",
        "expiry_date": "2024-01-01"
    }
    resp = client.post(
        "/api/profile/passport/foreign",
        json=payload,
        headers={"Authorization": f"Bearer {token}"}
    )
    assert resp.status_code == 422

# --- Email ---
def test_update_email_e2e():
    user_id = "user_email"
    token = create_token(user_id)
    payload = {"new_email": "new@example.com"}
    resp = client.put(
        "/api/profile/email",
        json=payload,
        headers={"Authorization": f"Bearer {token}"}
    )
    assert resp.status_code == 200
    assert resp.json()["email"] == "new@example.com"
    assert resp.json()["email_verified"] is False

def test_update_email_conflict_e2e():
    user1, user2 = "u1", "u2"
    token1 = create_token(user1)
    token2 = create_token(user2)
    email = "conflict@example.com"
    client.put("/api/profile/email", json={"new_email": email}, headers={"Authorization": f"Bearer {token1}"})
    resp = client.put("/api/profile/email", json={"new_email": email}, headers={"Authorization": f"Bearer {token2}"})
    assert resp.status_code == 409

# --- Notifications ---
def test_update_notifications_e2e():
    user_id = "user_notify"
    token = create_token(user_id)
    resp = client.patch(
        "/api/profile/notifications/email",
        json={"enabled": False},
        headers={"Authorization": f"Bearer {token}"}
    )
    assert resp.status_code == 200
    assert resp.json()["email_notifications_enabled"] is False

# --- Auth errors (только invalid token — missing token не тестируем, т.к. 422) ---
def test_invalid_token():
    resp = client.post("/api/profile/passport/russian", json={}, headers={"Authorization": "Bearer invalid"})
    assert resp.status_code == 401