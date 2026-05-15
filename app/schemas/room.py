from pydantic import BaseModel, Field


class RoomBase(BaseModel):
    number: str = Field(..., examples=["101"])
    room_type: str = Field(..., examples=["Deluxe"])
    price_per_night: int = Field(..., gt=0, examples=[450000])
    capacity: int = Field(1, gt=0, examples=[2])
    is_available: bool = True


class RoomCreate(RoomBase):
    pass


class RoomUpdate(BaseModel):
    number: str | None = None
    room_type: str | None = None
    price_per_night: int | None = Field(default=None, gt=0)
    capacity: int | None = Field(default=None, gt=0)
    is_available: bool | None = None


class RoomOut(RoomBase):
    id: int

    class Config:
        from_attributes = True
