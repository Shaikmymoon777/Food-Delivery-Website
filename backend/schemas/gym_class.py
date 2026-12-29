from datetime import datetime
from backend.schemas.base import CamelModel

class GymClassCreate(CamelModel):
    name: str
    description: str | None = None
    start_time: datetime
    duration_minutes: int
    capacity: int
    cancellation_deadline_hours: float

class GymClassUpdate(CamelModel):
    name: str | None = None
    description: str | None = None
    start_time: datetime | None = None
    duration_minutes: int | None = None
    capacity: int | None = None
    cancellation_deadline_hours: float | None = None

class GymClassOut(CamelModel):
    id: int
    name: str
    description: str | None = None
    trainer_id: int
    start_time: datetime
    duration_minutes: int
    capacity: int
    cancellation_deadline_hours: float
    status: str

class GymClassDetailOut(CamelModel):
    id: int
    name: str
    description: str | None = None
    trainer_id: int
    trainer_name: str
    start_time: datetime
    duration_minutes: int
    capacity: int
    cancellation_deadline_hours: float
    status: str

class GymClassStatusResponse(CamelModel):
    id: int
    status: str
    message: str

class AttendeeOut(CamelModel):
    booking_id: int
    member_id: int
    member_name: str
    booked_at: datetime

class GymClassAttendeesOut(CamelModel):
    gym_class_id: int
    remaining_capacity: int
    attendees: list[AttendeeOut]

