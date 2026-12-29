from sqlalchemy.orm import Session
from backend.models.gym_class import GymClass
from backend.models.booking import Booking
from backend.models.user_profile import UserProfile
from datetime import datetime

def create_gym_class(db: Session, trainer_id: int, name: str, description: str | None, start_time: datetime, duration_minutes: int, capacity: int, cancellation_deadline_hours: float) -> GymClass:
    db_gym_class = GymClass(
        trainer_id=trainer_id,
        name=name,
        description=description,
        start_time=start_time,
        duration_minutes=duration_minutes,
        capacity=capacity,
        cancellation_deadline_hours=cancellation_deadline_hours,
        status="Scheduled"
    )
    db.add(db_gym_class)
    db.commit()
    db.refresh(db_gym_class)
    return db_gym_class

def get_gym_class_by_id(db: Session, gym_class_id: int) -> GymClass | None:
    return db.query(GymClass).filter(GymClass.id == gym_class_id).first()

def get_gym_classes(db: Session, start_date: datetime | None = None, end_date: datetime | None = None):
    query = db.query(GymClass)
    if start_date:
        query = query.filter(GymClass.start_time >= start_date)
    if end_date:
        query = query.filter(GymClass.start_time <= end_date)
    return query.order_by(GymClass.id.asc()).all()

def update_gym_class(db: Session, gym_class: GymClass, **kwargs) -> GymClass:
    for key, value in kwargs.items():
        setattr(gym_class, key, value)
    db.commit()
    db.refresh(gym_class)
    return gym_class

def get_upcoming_classes_by_trainer(db: Session, trainer_id: int, now: datetime) -> list[GymClass]:
    return db.query(GymClass).filter(
        GymClass.trainer_id == trainer_id,
        GymClass.status == "Scheduled",
        GymClass.start_time > now
    ).all()

def get_classes_in_reminder_window(db: Session, now: datetime, window_end: datetime) -> list[GymClass]:
    return db.query(GymClass).filter(
        GymClass.status == "Scheduled",
        GymClass.start_time > now,
        GymClass.start_time <= window_end
    ).all()

def get_class_attendees(db: Session, gym_class_id: int):
    return db.query(Booking, UserProfile).join(
        UserProfile, Booking.member_id == UserProfile.account_id
    ).filter(
        Booking.gym_class_id == gym_class_id,
        Booking.status == "Confirmed"
    ).all()
