from fastapi import FastAPI
from app.endpoints.payment_router import router

app = FastAPI(title="Payment Service")
app.include_router(router)