# tests/unit/test_profile_service.py
import pytest
from datetime import date, timedelta
from app.services.profile_service import (
    add_russian_passport,
    update_russian_passport,
    add_foreign_passport,
    update_foreign_passport,
    update_email,
    update_phone,
    update_notifications,
    _profiles,
    _used_emails,
    _used_phones
)
from app.schemas.profile_schemas import (
    RussianPassportCreate,
    ForeignPassportCreate
)

@pytest.fixture(autouse=True)
def clear_storage():
    _profiles.clear()
    _used_emails.clear()
    _used_phones.clear()

def test_add_russian_passport_success():
    user_id = "user1"
    data = RussianPassportCreate(
        series="1234",
        number="567890",
        issued_by="МВД",
        issue_date=date(2020, 1, 1)
    )
    result = add_russian_passport(user_id, data)
    assert result["series"] == "1234"
    assert result["is_verified"] is False

def test_add_russian_passport_already_exists():
    user_id = "user1"
    data = RussianPassportCreate(series="1111", number="222222", issued_by="A", issue_date=date(2020, 1, 1))
    add_russian_passport(user_id, data)
    with pytest.raises(ValueError, match="already exists"):
        add_russian_passport(user_id, data)

def test_add_foreign_passport_issue_after_expiry():
    user_id = "user1"
    data = ForeignPassportCreate(
        passport_number="AB123456",
        issue_date=date(2025, 1, 1),
        expiry_date=date(2024, 1, 1)
    )
    with pytest.raises(ValueError, match="after expiry"):
        add_foreign_passport(user_id, data)

def test_update_email_success():
    user_id = "user1"
    email1 = "test1@example.com"
    email2 = "test2@example.com"

    update_email(user_id, email1)
    assert email1 in _used_emails

    update_email(user_id, email2)
    assert email1 not in _used_emails
    assert email2 in _used_emails

def test_update_email_conflict():
    user1, user2 = "u1", "u2"
    email = "shared@example.com"
    update_email(user1, email)
    with pytest.raises(ValueError, match="Email already used"):
        update_email(user2, email)

def test_update_notifications():
    user_id = "user1"
    assert update_notifications(user_id, True) is True
    assert update_notifications(user_id, False) is False