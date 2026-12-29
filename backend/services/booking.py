from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from datetime import datetime, timezone, timedelta
from backend.crud.booking import (
    create_booking, get_booking_by_id, get_active_confirmed_booking,
    count_confirmed_bookings, get_bookings_by_member, update_booking_status
)
from backend.crud.gym_class import get_gym_class_by_id
from backend.models.account import Account
from backend.crud.in_app_notification import create_in_app_notification

def book_class_service(db: Session, current_user: Account, gym_class_id: int):
    if current_user.role != "member":
        raise HTTPException(status_code=403, detail="caller is not a member")
    
    if current_user.status != "Active":
        raise HTTPException(status_code=409, detail="member account is not active")
        
    if gym_class_id <= 0:
        raise HTTPException(status_code=400, detail="gymClassId is not a valid positive integer")
        
    gym_class = get_gym_class_by_id(db, gym_class_id)
    if not gym_class:
        raise HTTPException(status_code=404, detail="gym class does not exist")
        
    if gym_class.status in ["Cancelled", "Completed"] or gym_class.start_time <= datetime.now(timezone.utc):
        raise HTTPException(status_code=409, detail="gym class has already started, is completed, or is cancelled")
        
    existing_booking = get_active_confirmed_booking(db, gym_class_id, current_user.id)
    if existing_booking:
        raise HTTPException(status_code=409, detail="member already has an active confirmed booking for the same gym class")
        
    # NFR-001: Lock the gym class row to prevent concurrent bookings exceeding capacity
    from backend.models.gym_class import GymClass
    db.query(GymClass).filter(GymClass.id == gym_class_id).with_for_update().first()
    
    confirmed_count = count_confirmed_bookings(db, gym_class_id)
    if confirmed_count >= gym_class.capacity:
        raise HTTPException(status_code=409, detail="active confirmed bookings have reached class capacity")
        
    now = datetime.now(timezone.utc)
    booking = create_booking(db, gym_class_id, current_user.id, now)
    
    create_in_app_notification(db, current_user.id, "class_booking_confirmed", "class_booking_confirmed")
    
    return booking

def get_member_bookings_service(db: Session, current_user: Account, member_id: int | None):
    if current_user.role != "member":
        raise HTTPException(status_code=403, detail="caller is not a member")
        
    if member_id is not None and member_id <= 0:
        raise HTTPException(status_code=400, detail="memberId query parameter is invalid")
        
    target_member_id = member_id if member_id is not None else current_user.id
    
    if target_member_id != current_user.id:
        raise HTTPException(status_code=403, detail="member tries to view bookings that are not their own")
        
    bookings = get_bookings_by_member(db, target_member_id)
    
    result = []
    for b in bookings:
        gym_class = get_gym_class_by_id(db, b.gym_class_id)
        if gym_class:
            result.append({
                "id": b.id,
                "gym_class_id": b.gym_class_id,
                "gym_class_name": gym_class.name,
                "start_time": gym_class.start_time,
                "cancellation_deadline_hours": gym_class.cancellation_deadline_hours,
                "member_id": b.member_id,
                "status": b.status,
                "booked_at": b.booked_at,
                "cancelled_at": b.cancelled_at
            })
    return result

def cancel_booking_service(db: Session, current_user: Account, booking_id: int):
    if current_user.role != "member":
        raise HTTPException(status_code=403, detail="caller is not a member")
        
    booking = get_booking_by_id(db, booking_id)
    if not booking:
        raise HTTPException(status_code=404, detail="booking does not exist")
        
    if booking.member_id != current_user.id:
        raise HTTPException(status_code=403, detail="member tries to cancel a booking that is not their own")
        
    if current_user.status != "Active":
        raise HTTPException(status_code=409, detail="member account is not active")
        
    if booking.status != "Confirmed":
        raise HTTPException(status_code=409, detail="booking status is not Confirmed")
        
    gym_class = get_gym_class_by_id(db, booking.gym_class_id)
    if gym_class:
        now = datetime.now(timezone.utc)
        deadline = gym_class.start_time - timedelta(hours=gym_class.cancellation_deadline_hours)
        if now > deadline:
            raise HTTPException(status_code=409, detail="remaining time before class start time is less than cancellation deadline hours")
            
    now = datetime.now(timezone.utc)
    updated_booking = update_booking_status(db, booking, "Cancelled", now)
    
    create_in_app_notification(db, current_user.id, "class_booking_cancelled", "class_booking_cancelled")
    
    return updated_booking
