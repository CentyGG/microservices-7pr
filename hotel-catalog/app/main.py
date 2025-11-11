from fastapi import FastAPI
from app.endpoints.hotel_catalog_router import hotel_router

app = FastAPI(title="Hotel Catalog Service")

app.include_router(hotel_router)