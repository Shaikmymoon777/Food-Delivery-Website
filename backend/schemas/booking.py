from datetime import datetime
from backend.schemas.base import CamelModel

class BookingCreate(CamelModel):
    gym_class_id: int

class BookingOut(CamelModel):
    id: int
    gym_class_id: int
    member_id: int
    status: str
    booked_at: datetime
    cancelled_at: datetime | None = None

class BookingCancelOut(CamelModel):
    id: int
    gym_class_id: int
    member_id: int
    status: str
    booked_at: datetime
    cancelled_at: datetime

class BookingListOut(CamelModel):
    id: int
    gym_class_id: int
    gym_class_name: str
    start_time: datetime
    cancellation_deadline_hours: float
    member_id: int
    status: str
    booked_at: datetime
    cancelled_at: datetime | None = None
