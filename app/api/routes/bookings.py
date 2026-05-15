from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.models.booking import Booking
from app.models.room import Room
from app.schemas.booking import BookingCreate, BookingOut, BookingUpdate

router = APIRouter(prefix="/bookings", tags=["Bookings"])


@router.get(
    "/",
    response_model=list[BookingOut],
    summary="List Bookings / Barcha bronlarni ko‘rish",
)
def list_bookings(db: Session = Depends(get_db)):
    """
    Bu endpoint barcha bronlarni chiqaradi.
    GET metodi ma'lumotlarni ko‘rish uchun ishlatiladi.
    """
    return db.query(Booking).all()


@router.post(
    "/",
    response_model=BookingOut,
    status_code=status.HTTP_201_CREATED,
    summary="Add Booking / Yangi bron qo‘shish",
)
def add_booking(booking_data: BookingCreate, db: Session = Depends(get_db)):
    """
    Bu endpoint yangi bron yaratadi.
    POST metodi yangi ma'lumot qo‘shish uchun ishlatiladi.
    """
    room = db.query(Room).filter(Room.id == booking_data.room_id).first()

    if not room:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Xona topilmadi",
        )

    new_booking = Booking(**booking_data.model_dump())

    db.add(new_booking)
    db.commit()
    db.refresh(new_booking)

    return new_booking


@router.get(
    "/{booking_id}",
    response_model=BookingOut,
    summary="Retrieve Booking / Bitta bronni ID orqali ko‘rish",
)
def retrieve_booking(booking_id: int, db: Session = Depends(get_db)):
    """
    Bu endpoint booking_id orqali bitta bronni chiqaradi.
    Agar bron topilmasa 404 error qaytaradi.
    """
    booking = db.query(Booking).filter(Booking.id == booking_id).first()

    if not booking:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Bron topilmadi",
        )

    return booking


@router.put(
    "/{booking_id}",
    response_model=BookingOut,
    summary="Edit Booking / Bron ma'lumotlarini yangilash",
)
def edit_booking(
    booking_id: int,
    booking_data: BookingUpdate,
    db: Session = Depends(get_db),
):
    """
    Bu endpoint mavjud bronni yangilaydi.
    PUT metodi bor ma'lumotni o‘zgartirish uchun ishlatiladi.
    """
    booking = db.query(Booking).filter(Booking.id == booking_id).first()

    if not booking:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Bron topilmadi",
        )

    update_data = booking_data.model_dump(exclude_unset=True)

    if "room_id" in update_data:
        room = db.query(Room).filter(Room.id == update_data["room_id"]).first()
        if not room:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Yangi xona topilmadi",
            )

    for key, value in update_data.items():
        setattr(booking, key, value)

    db.commit()
    db.refresh(booking)

    return booking


@router.delete(
    "/{booking_id}",
    summary="Remove Booking / Bronni o‘chirish",
)
def remove_booking(booking_id: int, db: Session = Depends(get_db)):
    """
    Bu endpoint bronni database ichidan o‘chiradi.
    DELETE metodi ma'lumotni o‘chirish uchun ishlatiladi.
    """
    booking = db.query(Booking).filter(Booking.id == booking_id).first()

    if not booking:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Bron topilmadi",
        )

    db.delete(booking)
    db.commit()

    return {
        "message": "Bron muvaffaqiyatli o‘chirildi",
        "deleted_booking_id": booking_id,
    }
