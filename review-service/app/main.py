from fastapi import FastAPI
from app.endpoints.review_router import router

app = FastAPI(title="Reviews Service")
app.include_router(router)