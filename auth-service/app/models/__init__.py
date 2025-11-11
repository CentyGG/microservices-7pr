from pydantic import BaseModel, EmailStr, validator
from datetime import datetime
from uuid import UUID

class UserRegisterRequest(BaseModel):
    email: EmailStr
    password: str
    full_name: str

    @validator('password')
    def password_must_be_long(cls, v):
        if len(v) < 4:
            raise ValueError('Password must be at least 4 characters')
        return v

class UserResponse(BaseModel):
    user_id: UUID
    email: EmailStr
    full_name: str
    created_at: datetime

    class Config:
        from_attributes = True

class LoginRequest(BaseModel):
    email: EmailStr
    password: str

class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    expires_in: int
    user_id: UUID