import pytest
from jose import jwt
from uuid import uuid4
from fastapi.testclient import TestClient
from app.main import app
from app.settings import settings

client = TestClient(app)

# Утилиты для генерации токенов
def create_token(user_id: str, role: str = "USER"):
    return jwt.encode({"sub": user_id, "role": role}, settings.SECRET_KEY, algorithm=settings.ALGORITHM)

# Фикстура для очистки in-memory storage
@pytest.fixture(autouse=True)
def clear_storage():
    from app.services.review_service import _reviews, _bookings_with_reviews
    _reviews.clear()
    _bookings_with_reviews.clear()

# === E2E Тесты ===

def test_create_review_success():
    user_id = str(uuid4())
    booking_id = str(uuid4())
    token = create_token(user_id)
    payload = {"booking_id": booking_id, "rating": 5, "comment": "Great service!"}

    response = client.post(
        "/api/reviews/",
        json=payload,
        headers={"Authorization": f"Bearer {token}"}
    )
    assert response.status_code == 200
    data = response.json()
    assert data["booking_id"] == booking_id
    assert data["user_id"] == user_id
    assert data["rating"] == 5
    assert data["status"] == "pending"

def test_create_review_duplicate_booking():
    user_id = str(uuid4())
    booking_id = str(uuid4())
    token = create_token(user_id)
    payload = {"booking_id": booking_id, "rating": 4, "comment": "First review"}

    # Первое создание — OK
    r1 = client.post("/api/reviews/", json=payload, headers={"Authorization": f"Bearer {token}"})
    assert r1.status_code == 200

    # Повторное — конфликт
    r2 = client.post("/api/reviews/", json=payload, headers={"Authorization": f"Bearer {token}"})
    assert r2.status_code == 409
    assert "already exists" in r2.json()["detail"]

def test_update_review_success():
    user_id = str(uuid4())
    booking_id = str(uuid4())
    token = create_token(user_id)
    create_payload = {"booking_id": booking_id, "rating": 3, "comment": "OK"}
    r1 = client.post("/api/reviews/", json=create_payload, headers={"Authorization": f"Bearer {token}"})
    review_id = r1.json()["review_id"]

    update_payload = {"rating": 5, "comment": "Actually amazing!"}
    r2 = client.put(
        f"/api/reviews/{review_id}",
        json=update_payload,
        headers={"Authorization": f"Bearer {token}"}
    )
    assert r2.status_code == 200
    data = r2.json()
    assert data["rating"] == 5
    assert data["comment"] == "Actually amazing!"
    assert data["status"] == "pending"  # обновление сбрасывает статус

def test_update_review_forbidden():
    owner_id = str(uuid4())
    attacker_id = str(uuid4())
    booking_id = str(uuid4())
    owner_token = create_token(owner_id)
    attacker_token = create_token(attacker_id)

    r1 = client.post("/api/reviews/", json={"booking_id": booking_id, "rating": 5, "comment": "Mine"}, headers={"Authorization": f"Bearer {owner_token}"})
    review_id = r1.json()["review_id"]

    r2 = client.put(
        f"/api/reviews/{review_id}",
        json={"rating": 1, "comment": "Hacked!"},
        headers={"Authorization": f"Bearer {attacker_token}"}
    )
    assert r2.status_code == 403
    assert "Forbidden" in r2.json()["detail"]

def test_approve_review_by_moderator():
    user_id = str(uuid4())
    booking_id = str(uuid4())
    user_token = create_token(user_id)
    mod_token = create_token(str(uuid4()), role="MODERATOR")

    r1 = client.post("/api/reviews/", json={"booking_id": booking_id, "rating": 4, "comment": "Nice"}, headers={"Authorization": f"Bearer {user_token}"})
    review_id = r1.json()["review_id"]

    r2 = client.post(f"/api/reviews/{review_id}/approve", headers={"Authorization": f"Bearer {mod_token}"})
    assert r2.status_code == 200
    data = r2.json()
    assert data["review_id"] == review_id
    assert data["status"] == "approved"

def test_approve_review_by_user_fails():
    user_id = str(uuid4())
    booking_id = str(uuid4())
    user_token = create_token(user_id)

    r1 = client.post("/api/reviews/", json={"booking_id": booking_id, "rating": 4, "comment": "Nice"}, headers={"Authorization": f"Bearer {user_token}"})
    review_id = r1.json()["review_id"]

    r2 = client.post(f"/api/reviews/{review_id}/approve", headers={"Authorization": f"Bearer {user_token}"})
    assert r2.status_code == 403
    assert "Forbidden" in r2.json()["detail"]

def test_delete_own_review():
    user_id = str(uuid4())
    booking_id = str(uuid4())
    token = create_token(user_id)
    r1 = client.post("/api/reviews/", json={"booking_id": booking_id, "rating": 2, "comment": "Meh"}, headers={"Authorization": f"Bearer {token}"})
    review_id = r1.json()["review_id"]

    r2 = client.delete(f"/api/reviews/{review_id}", headers={"Authorization": f"Bearer {token}"})
    assert r2.status_code == 200
    assert f"Review {review_id} deleted successfully" in r2.json()["message"]

def test_delete_other_review_as_admin():
    owner_id = str(uuid4())
    admin_id = str(uuid4())
    booking_id = str(uuid4())
    owner_token = create_token(owner_id)
    admin_token = create_token(admin_id, role="ADMIN")

    r1 = client.post("/api/reviews/", json={"booking_id": booking_id, "rating": 5, "comment": "Owner review"}, headers={"Authorization": f"Bearer {owner_token}"})
    review_id = r1.json()["review_id"]

    r2 = client.delete(f"/api/reviews/{review_id}", headers={"Authorization": f"Bearer {admin_token}"})
    assert r2.status_code == 200

def test_delete_other_review_forbidden():
    owner_id = str(uuid4())
    attacker_id = str(uuid4())
    booking_id = str(uuid4())
    owner_token = create_token(owner_id)
    attacker_token = create_token(attacker_id)

    r1 = client.post("/api/reviews/", json={"booking_id": booking_id, "rating": 5, "comment": "Mine"}, headers={"Authorization": f"Bearer {owner_token}"})
    review_id = r1.json()["review_id"]

    r2 = client.delete(f"/api/reviews/{review_id}", headers={"Authorization": f"Bearer {attacker_token}"})
    assert r2.status_code == 403

def test_invalid_token():
    response = client.post("/api/reviews/", json={"booking_id": str(uuid4()), "rating": 5, "comment": "Test"}, headers={"Authorization": "Bearer invalidtoken"})
    assert response.status_code == 401

def test_missing_token():
    response = client.post("/api/reviews/", json={"booking_id": str(uuid4()), "rating": 5, "comment": "Test"})
    assert response.status_code == 401