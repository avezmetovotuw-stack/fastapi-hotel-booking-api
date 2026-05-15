from fastapi import FastAPI
from app.api.routes import rooms, bookings
from app.core.config import settings
from app.db.session import Base, engine
from app import models  # noqa: F401

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title=settings.APP_NAME,
    description="Hotel xonalari va bronlarni boshqarish uchun FastAPI REST API loyihasi.",
    version="1.0.0",
)

app.include_router(rooms.router, prefix="/api/v1")
app.include_router(bookings.router, prefix="/api/v1")


@app.get("/", tags=["Root"])
def root():
    return {"message": "Hotel Booking API ishlayapti", "docs": "/docs"}


@app.get("/health", tags=["Health"])
def health_check():
    return {"status": "ok"}
