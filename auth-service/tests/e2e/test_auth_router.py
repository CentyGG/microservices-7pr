# tests/e2e/test_auth_router.py
import pytest
import httpx
import time

BASE_URL = "http://localhost:8000"

# Небольшая пауза, чтобы сервер успел запуститься (если запускаешь вручную — можно убрать)
time.sleep(1)

def test_register_and_login_flow():
    client = httpx.Client()

    email = "e2e_test@example.com"
    password = "e2e_pass123"
    full_name = "E2E User"

    # 1. Регистрация
    reg_response = client.post(
        f"{BASE_URL}/api/auth/register",
        json={
            "email": email,
            "password": password,
            "full_name": full_name
        }
    )
    assert reg_response.status_code == 200
    user_id = reg_response.json()["user_id"]

    # 2. Вход
    login_response = client.post(
        f"{BASE_URL}/api/auth/login",
        json={
            "email": email,
            "password": password
        }
    )
    assert login_response.status_code == 200
    token_data = login_response.json()
    assert "access_token" in token_data
    assert token_data["user_id"] == user_id

    # 3. Повторная регистрация → 400
    reg2_response = client.post(
        f"{BASE_URL}/api/auth/register",
        json={
            "email": email,
            "password": "another",
            "full_name": "Another"
        }
    )
    assert reg2_response.status_code == 400

    # 4. Вход с неверным паролем → 401
    bad_login = client.post(
        f"{BASE_URL}/api/auth/login",
        json={
            "email": email,
            "password": "wrong"
        }
    )
    assert bad_login.status_code == 401

    client.close()