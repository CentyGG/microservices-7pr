from fastapi import FastAPI
from fastapi.security import OAuth2PasswordBearer
from app.endpoints.profile_router import router

# Создай зависимость для авторизации
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")  # ← не используется, но нужен для Swagger

app = FastAPI(title="User Profile Service", version="0.1.0")

app.include_router(router)