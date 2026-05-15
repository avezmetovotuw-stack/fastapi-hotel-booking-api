from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from app.models.room import Room
from app.schemas.room import RoomCreate, RoomUpdate


def get_rooms(db: Session):
    return db.query(Room).order_by(Room.id.desc()).all()


def get_room(db: Session, room_id: int):
    room = db.query(Room).filter(Room.id == room_id).first()
    if not room:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Room not found")
    return room


def create_room(db: Session, payload: RoomCreate):
    exists = db.query(Room).filter(Room.number == payload.number).first()
    if exists:
        raise HTTPException(status_code=400, detail="Room number already exists")
    room = Room(**payload.model_dump())
    db.add(room)
    db.commit()
    db.refresh(room)
    return room


def update_room(db: Session, room_id: int, payload: RoomUpdate):
    room = get_room(db, room_id)
    for key, value in payload.model_dump(exclude_unset=True).items():
        setattr(room, key, value)
    db.commit()
    db.refresh(room)
    return room


def delete_room(db: Session, room_id: int):
    room = get_room(db, room_id)
    db.delete(room)
    db.commit()
    return {"message": "Room deleted successfully"}
