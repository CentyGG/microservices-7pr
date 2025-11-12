from typing import Dict, Set
from datetime import date
from app.schemas.profile_schemas import (
    RussianPassportCreate,
    RussianPassportUpdate,
    ForeignPassportCreate,
    ForeignPassportUpdate
)

# In-memory storage
_profiles: Dict[str, dict] = {}
_used_emails: Set[str] = set()
_used_phones: Set[str] = set()

def get_profile(user_id: str) -> dict:
    if user_id not in _profiles:
        _profiles[user_id] = {
            "user_id": user_id,
            "russian_passport": None,
            "foreign_passport": None,
            "email": "",
            "phone": "",
            "email_notifications_enabled": True
        }
    return _profiles[user_id]

def add_russian_passport(user_id: str, passport_data: RussianPassportCreate):
    profile = get_profile(user_id)
    if profile["russian_passport"] is not None:
        raise ValueError("Russian passport already exists")
    profile["russian_passport"] = {
        "series": passport_data.series,
        "number": passport_data.number,
        "issued_by": passport_data.issued_by,
        "issue_date": passport_data.issue_date,
        "is_verified": False
    }
    return profile["russian_passport"]

def update_russian_passport(user_id: str, passport_data: RussianPassportUpdate):
    profile = get_profile(user_id)
    if profile["russian_passport"] is None:
        raise ValueError("Russian passport not found")
    profile["russian_passport"] = {
        "series": passport_data.series,
        "number": passport_data.number,
        "issued_by": passport_data.issued_by,
        "issue_date": passport_data.issue_date,
        "is_verified": False
    }
    return profile["russian_passport"]

def add_foreign_passport(user_id: str, passport_data: ForeignPassportCreate):
    if passport_data.issue_date > passport_data.expiry_date:
        raise ValueError("Issue date cannot be after expiry date")
    profile = get_profile(user_id)
    if profile["foreign_passport"] is not None:
        raise ValueError("Foreign passport already exists")
    profile["foreign_passport"] = {
        "passport_number": passport_data.passport_number,
        "issue_date": passport_data.issue_date,
        "expiry_date": passport_data.expiry_date,
        "is_verified": False
    }
    return profile["foreign_passport"]

def update_foreign_passport(user_id: str, passport_data: ForeignPassportUpdate):
    if passport_data.issue_date > passport_data.expiry_date:
        raise ValueError("Issue date cannot be after expiry date")
    profile = get_profile(user_id)
    if profile["foreign_passport"] is None:
        raise ValueError("Foreign passport not found")
    profile["foreign_passport"] = {
        "passport_number": passport_data.passport_number,
        "issue_date": passport_data.issue_date,
        "expiry_date": passport_data.expiry_date,
        "is_verified": False
    }
    return profile["foreign_passport"]

def update_email(user_id: str, new_email: str):
    profile = get_profile(user_id)
    if profile["email"] and profile["email"] != new_email:
        _used_emails.discard(profile["email"])
    if new_email in _used_emails:
        raise ValueError("Email already used")
    _used_emails.add(new_email)
    profile["email"] = new_email
    return new_email

def update_phone(user_id: str, phone: str):
    profile = get_profile(user_id)
    if profile["phone"] and profile["phone"] != phone:
        _used_phones.discard(profile["phone"])
    if phone in _used_phones:
        raise ValueError("Phone already used")
    _used_phones.add(phone)
    profile["phone"] = phone
    return phone

def update_notifications(user_id: str, enabled: bool):
    profile = get_profile(user_id)
    profile["email_notifications_enabled"] = enabled
    return enabled