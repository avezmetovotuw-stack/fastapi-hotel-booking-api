from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from app.models.booking import Booking
from app.models.room import Room
from app.schemas.booking import BookingCreate, BookingUpdate


def get_bookings(db: Session):
    return db.query(Booking).order_by(Booking.id.desc()).all()


def get_booking(db: Session, booking_id: int):
    booking = db.query(Booking).filter(Booking.id == booking_id).first()
    if not booking:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Booking not found")
    return booking


def _ensure_room_can_book(db: Session, room_id: int):
    room = db.query(Room).filter(Room.id == room_id).first()
    if not room:
        raise HTTPException(status_code=404, detail="Room not found")
    if not room.is_available:
        raise HTTPException(status_code=400, detail="Room is not available")
    return room


def create_booking(db: Session, payload: BookingCreate):
    _ensure_room_can_book(db, payload.room_id)
    booking = Booking(**payload.model_dump())
    db.add(booking)
    db.commit()
    db.refresh(booking)
    return booking


def update_booking(db: Session, booking_id: int, payload: BookingUpdate):
    booking = get_booking(db, booking_id)
    for key, value in payload.model_dump(exclude_unset=True).items():
        setattr(booking, key, value)
    db.commit()
    db.refresh(booking)
    return booking


def delete_booking(db: Session, booking_id: int):
    booking = get_booking(db, booking_id)
    db.delete(booking)
    db.commit()
    return {"message": "Booking deleted successfully"}
