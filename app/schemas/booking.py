from datetime import date
from pydantic import BaseModel, Field, field_validator


class BookingBase(BaseModel):
    guest_name: str = Field(..., min_length=2, examples=["Nurbek Temirov"])
    phone: str = Field(..., examples=["+998901234567"])
    check_in: date
    check_out: date
    room_id: int

    @field_validator("phone")
    @classmethod
    def validate_phone(cls, value: str) -> str:
        cleaned = value.replace("+", "", 1)
        if not cleaned.isdigit():
            raise ValueError("Telefon raqam faqat raqam va boshida + belgisi bo'lishi mumkin")
        return value

    @field_validator("check_out")
    @classmethod
    def validate_dates(cls, check_out: date, info):
        check_in = info.data.get("check_in")
        if check_in and check_out <= check_in:
            raise ValueError("check_out sanasi check_in sanasidan keyin bo'lishi kerak")
        return check_out


class BookingCreate(BookingBase):
    pass


class BookingUpdate(BaseModel):
    guest_name: str | None = None
    phone: str | None = None
    check_in: date | None = None
    check_out: date | None = None
    status: str | None = Field(default=None, examples=["confirmed", "cancelled"])


class BookingOut(BookingBase):
    id: int
    status: str

    class Config:
        from_attributes = True
