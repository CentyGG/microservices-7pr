# tests/unit/test_auth_service.py
import pytest
from unittest.mock import AsyncMock
from app.models import UserRegisterRequest
from app.schemas.user import User
from app.services.auth_service import AuthService


@pytest.fixture
def mock_repo():
    repo = AsyncMock()
    return repo

# Тест регистрации
@pytest.mark.asyncio
async def test_register_user_success(mock_repo):
    # Arrange
    user_data = UserRegisterRequest(
        email="test@example.com",
        password="pass1234",
        full_name="Тест"
    )
    mock_repo.get_user_by_email.return_value = None
    mock_repo.create_user.return_value = User(
        id="a1b2c3d4-e5f6-7890-g1h2-i3j4k5l6m7n8",
        email="test@example.com",
        hashed_password="pass1234",
        full_name="Тест"
    )

    service = AuthService(mock_repo)

    # Act
    user = await service.register_user(user_data)

    # Assert
    assert user.email == "test@example.com"
    mock_repo.create_user.assert_called_once()

# Тест регистрации: email уже существует
@pytest.mark.asyncio
async def test_register_user_email_exists(mock_repo):
    user_data = UserRegisterRequest(
        email="exists@example.com",
        password="pass1234",
        full_name="Тест"
    )
    mock_repo.get_user_by_email.return_value = User(
        id="...", email="exists@example.com", hashed_password="...", full_name="..."
    )
    service = AuthService(mock_repo)

    with pytest.raises(ValueError, match="Email already registered"):
        await service.register_user(user_data)

# Тест аутентификации: успех
@pytest.mark.asyncio
async def test_authenticate_user_success(mock_repo):
    mock_repo.get_user_by_email.return_value = User(
        id="a1b2c3d4-e5f6-7890-g1h2-i3j4k5l6m7n8",
        email="user@example.com",
        hashed_password="mypass123",  # открытое значение!
        full_name="Иван"
    )
    service = AuthService(mock_repo)
    user = await service.authenticate_user("user@example.com", "mypass123")

    assert user is not None
    assert user.email == "user@example.com"

# Тест аутентификации: неверный пароль
@pytest.mark.asyncio
async def test_authenticate_user_wrong_password(mock_repo):
    mock_repo.get_user_by_email.return_value = User(
        id="...", email="user@example.com", hashed_password="correct", full_name="Иван"
    )
    service = AuthService(mock_repo)
    user = await service.authenticate_user("user@example.com", "wrong")

    assert user is None

# Тест аутентификации: пользователь не найден
@pytest.mark.asyncio
async def test_authenticate_user_not_found(mock_repo):
    mock_repo.get_user_by_email.return_value = None
    service = AuthService(mock_repo)
    user = await service.authenticate_user("notfound@example.com", "pass")

    assert user is None