from fastapi import FastAPI
from app.endpoints.booking_router import router

app = FastAPI(title="Booking Service")
app.include_router(router)