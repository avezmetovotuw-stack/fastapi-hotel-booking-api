from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.models.room import Room
from app.schemas.room import RoomCreate, RoomOut, RoomUpdate

router = APIRouter(prefix="/rooms", tags=["Rooms"])


@router.get(
    "/",
    response_model=list[RoomOut],
    summary="List Rooms / Barcha xonalarni ko‘rish",
)
def list_rooms(db: Session = Depends(get_db)):
    """
    Bu endpoint database ichidagi barcha xonalarni chiqaradi.
    GET metodi ma'lumotlarni ko‘rish uchun ishlatiladi.
    """
    return db.query(Room).all()


@router.post(
    "/",
    response_model=RoomOut,
    status_code=status.HTTP_201_CREATED,
    summary="Add Room / Yangi xona qo‘shish",
)
def add_room(room_data: RoomCreate, db: Session = Depends(get_db)):
    """
    Bu endpoint yangi xona qo‘shadi.
    POST metodi yangi ma'lumot yaratish uchun ishlatiladi.
    """
    new_room = Room(**room_data.model_dump())

    db.add(new_room)
    db.commit()
    db.refresh(new_room)

    return new_room


@router.get(
    "/{room_id}",
    response_model=RoomOut,
    summary="Retrieve Room / Bitta xonani ID orqali ko‘rish",
)
def retrieve_room(room_id: int, db: Session = Depends(get_db)):
    """
    Bu endpoint room_id orqali bitta xonani topib chiqaradi.
    Agar xona topilmasa 404 error qaytaradi.
    """
    room = db.query(Room).filter(Room.id == room_id).first()

    if not room:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Xona topilmadi",
        )

    return room


@router.put(
    "/{room_id}",
    response_model=RoomOut,
    summary="Edit Room / Xona ma'lumotlarini yangilash",
)
def edit_room(room_id: int, room_data: RoomUpdate, db: Session = Depends(get_db)):
    """
    Bu endpoint mavjud xonani yangilaydi.
    PUT metodi bor ma'lumotni o‘zgartirish uchun ishlatiladi.
    """
    room = db.query(Room).filter(Room.id == room_id).first()

    if not room:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Xona topilmadi",
        )

    update_data = room_data.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(room, key, value)

    db.commit()
    db.refresh(room)

    return room


@router.delete(
    "/{room_id}",
    summary="Remove Room / Xonani o‘chirish",
)
def remove_room(room_id: int, db: Session = Depends(get_db)):
    """
    Bu endpoint xonani database ichidan o‘chiradi.
    DELETE metodi ma'lumotni o‘chirish uchun ishlatiladi.
    """
    room = db.query(Room).filter(Room.id == room_id).first()

    if not room:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Xona topilmadi",
        )

    db.delete(room)
    db.commit()

    return {
        "message": "Xona muvaffaqiyatli o‘chirildi",
        "deleted_room_id": room_id,
    }
