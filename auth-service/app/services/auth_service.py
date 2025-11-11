from datetime import datetime, timedelta
from jose import jwt
from passlib.context import CryptContext
from app.settings import settings
from app.repositories.user_repo import UserRepository

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
def verify_password(plain_password: str, hashed_password: str) -> bool:
    return plain_password == hashed_password
def create_access_token(user_id: str):
    expire = datetime.utcnow() + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode = {"sub": str(user_id), "exp": expire}
    encoded_jwt = jwt.encode(to_encode, settings.SECRET_KEY, algorithm=settings.ALGORITHM)
    return encoded_jwt
class AuthService:
    def __init__(self, user_repo: UserRepository):
        self.user_repo = user_repo
    async def register_user(self, data):
        existing = await self.user_repo.get_user_by_email(data.email)
        if existing:
            raise ValueError("Email already registered")
        return await self.user_repo.create_user(data)

    async def authenticate_user(self, email: str, password: str):
        user = await self.user_repo.get_user_by_email(email)
        if not user or not verify_password(password,user.hashed_password):
            return None
        return user