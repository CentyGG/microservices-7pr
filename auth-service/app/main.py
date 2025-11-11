from fastapi import FastAPI
from app.endpoints.auth_router import auth_router
from app.schemas.base_schema import Base
from app.database import engine

app = FastAPI(title="Auth Service")

@app.on_event("startup")
async def startup():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

app.include_router(auth_router)