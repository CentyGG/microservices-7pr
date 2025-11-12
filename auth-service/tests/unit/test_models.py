# tests/unit/test_models.py
import pytest
from pydantic import ValidationError
from app.models import UserRegisterRequest

def test_valid_user_register_request():
    data = {
        "email": "user@example.com",
        "password": "pass1234",
        "full_name": "Иван Иванов"
    }
    user = UserRegisterRequest(**data)
    assert user.email == "user@example.com"
    assert user.password == "pass1234"

def test_password_too_short():
    with pytest.raises(ValidationError, match="Password must be at least 4 characters"):
        UserRegisterRequest(
            email="user@example.com",
            password="123",  # < 4 символов
            full_name="Иван Иванов"
        )

def test_invalid_email():
    with pytest.raises(ValidationError):
        UserRegisterRequest(
            email="invalid-email",
            password="pass1234",
            full_name="Иван Иванов"
        )