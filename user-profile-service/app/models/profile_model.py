from typing import Optional
from datetime import date

class UserProfile:
    def __init__(self, user_id: str):
        self.user_id = user_id
        self.russian_passport: Optional[dict] = None
        self.foreign_passport: Optional[dict] = None
        self.email: str = ""
        self.phone: str = ""
        self.email_notifications_enabled: bool = True

    def to_dict(self):
        return {
            "user_id": self.user_id,
            "russian_passport": self.russian_passport,
            "foreign_passport": self.foreign_passport,
            "email": self.email,
            "phone": self.phone,
            "email_notifications_enabled": self.email_notifications_enabled
        }