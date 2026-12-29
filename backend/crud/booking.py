from sqlalchemy.orm import Session
from backend.models.booking import Booking
from backend.models.user_profile import UserProfile
from datetime import datetime

def create_booking(db: Session, gym_class_id: int, member_id: int, booked_at: datetime) -> Booking:
    db_booking = Booking(
        gym_class_id=gym_class_id,
        member_id=member_id,
        status="Confirmed",
        booked_at=booked_at
    )
    db.add(db_booking)
    db.commit()
    db.refresh(db_booking)
    return db_booking

def get_booking_by_id(db: Session, booking_id: int) -> Booking | None:
    return db.query(Booking).filter(Booking.id == booking_id).first()

def get_active_confirmed_booking(db: Session, gym_class_id: int, member_id: int) -> Booking | None:
    return db.query(Booking).filter(
        Booking.gym_class_id == gym_class_id,
        Booking.member_id == member_id,
        Booking.status == "Confirmed"
    ).first()

def count_confirmed_bookings(db: Session, gym_class_id: int) -> int:
    return db.query(Booking).filter(
        Booking.gym_class_id == gym_class_id,
        Booking.status == "Confirmed"
    ).count()

def get_bookings_by_member(db: Session, member_id: int) -> list[Booking]:
    return db.query(Booking).filter(Booking.member_id == member_id).order_by(Booking.id.asc()).all()

def get_confirmed_bookings_by_class(db: Session, gym_class_id: int) -> list[Booking]:
    return db.query(Booking).filter(
        Booking.gym_class_id == gym_class_id,
        Booking.status == "Confirmed"
    ).all()

def update_booking_status(db: Session, booking: Booking, status: str, cancelled_at: datetime | None = None) -> Booking:
    booking.status = status
    if cancelled_at:
        booking.cancelled_at = cancelled_at
    db.commit()
    db.refresh(booking)
    return booking

def get_confirmed_attendees_for_class(db: Session, gym_class_id: int):
    return db.query(Booking, UserProfile).join(
        UserProfile, Booking.member_id == UserProfile.account_id
    ).filter(
        Booking.gym_class_id == gym_class_id,
        Booking.status == "Confirmed"
    ).order_by(Booking.booked_at.asc()).all()

