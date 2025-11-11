from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from app.database import get_db
from app.repositories.user_repo import UserRepository
from app.services.auth_service import AuthService, create_access_token
from app.models import UserRegisterRequest, LoginRequest, UserResponse, TokenResponse
from uuid import UUID
auth_router = APIRouter(prefix="/api/auth", tags=["Auth"])
@auth_router.post("/register", response_model=UserResponse)
async def register(user_data: UserRegisterRequest, db: AsyncSession = Depends(get_db)):
    repo = UserRepository(db)
    service = AuthService(repo)
    try:
        user = await service.register_user(user_data)
        return UserResponse(
            user_id=user.id,
            email=user.email,
            full_name=user.full_name,
            created_at=user.created_at
        )
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
@auth_router.post("/login", response_model=TokenResponse)
async def login(login_data: LoginRequest, db: AsyncSession = Depends(get_db)):
    repo = UserRepository(db)
    service = AuthService(repo)
    user = await service.authenticate_user(login_data.email, login_data.password)
    if not user:
        raise HTTPException(status_code=401, detail="Invalid email or password")
    access_token = create_access_token(str(user.id))
    return TokenResponse(
        access_token=access_token,
        token_type="bearer",
        expires_in=3600,
        user_id=user.id
    )