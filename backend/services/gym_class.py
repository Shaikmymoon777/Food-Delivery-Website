from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from datetime import datetime, timezone
from backend.crud.gym_class import create_gym_class, get_gym_class_by_id, get_gym_classes, update_gym_class
from backend.crud.user_profile import get_user_profile_by_account_id, get_user_profile_by_id
from backend.crud.booking import count_confirmed_bookings, get_confirmed_bookings_by_class, update_booking_status
from backend.models.account import Account
from backend.crud.in_app_notification import create_in_app_notification

def create_class_service(db: Session, current_user: Account, name: str, description: str | None, start_time: datetime, duration_minutes: int, capacity: int, cancellation_deadline_hours: float):
    if capacity < 1:
        raise HTTPException(status_code=400, detail="capacity < 1")
    if cancellation_deadline_hours < 0:
        raise HTTPException(status_code=400, detail="cancellationDeadlineHours < 0 or cancellationDeadlineHours is null")
    if start_time <= datetime.now(timezone.utc):
        raise HTTPException(status_code=400, detail="startTime <= current_time")
    
    profile = get_user_profile_by_account_id(db, current_user.id)
    if not profile:
        from backend.crud.user_profile import create_user_profile
        profile = create_user_profile(db, current_user.id, current_user.email.split('@')[0], None)
        
    return create_gym_class(db, profile.id, name, description, start_time, duration_minutes, capacity, cancellation_deadline_hours)

def get_classes_service(db: Session, start_date: datetime | None, end_date: datetime | None):
    classes = get_gym_classes(db, start_date, end_date)
    result = []
    for c in classes:
        trainer = get_user_profile_by_id(db, c.trainer_id)
        result.append({
            "id": c.id,
            "name": c.name,
            "description": c.description,
            "trainer_id": c.trainer_id,
            "trainer_name": trainer.full_name if trainer else "Unknown",
            "start_time": c.start_time,
            "duration_minutes": c.duration_minutes,
            "capacity": c.capacity,
            "cancellation_deadline_hours": c.cancellation_deadline_hours,
            "status": c.status
        })
    return result

def get_class_by_id_service(db: Session, gym_class_id: int):
    c = get_gym_class_by_id(db, gym_class_id)
    if not c:
        raise HTTPException(status_code=404, detail="gym_class not found")
    trainer = get_user_profile_by_id(db, c.trainer_id)
    return {
        "id": c.id,
        "name": c.name,
        "description": c.description,
        "trainer_id": c.trainer_id,
        "trainer_name": trainer.full_name if trainer else "Unknown",
        "start_time": c.start_time,
        "duration_minutes": c.duration_minutes,
        "capacity": c.capacity,
        "cancellation_deadline_hours": c.cancellation_deadline_hours,
        "status": c.status
    }

def update_class_service(db: Session, current_user: Account, gym_class_id: int, update_data: dict):
    c = get_gym_class_by_id(db, gym_class_id)
    if not c:
        raise HTTPException(status_code=404, detail="gym_class not found")
        
    profile = get_user_profile_by_account_id(db, current_user.id)
    if not profile or c.trainer_id != profile.id:
        raise HTTPException(status_code=403, detail="gym_class.trainer_id != caller profile id")
        
    if c.status in ["Cancelled", "Completed"]:
        raise HTTPException(status_code=409, detail="gym_class.status == Cancelled or gym_class.status == Completed")
        
    if "capacity" in update_data and update_data["capacity"] is not None:
        if update_data["capacity"] < 1:
            raise HTTPException(status_code=400, detail="capacity is not null and capacity < 1")
        confirmed_bookings = count_confirmed_bookings(db, gym_class_id)
        if update_data["capacity"] < confirmed_bookings:
            raise HTTPException(status_code=409, detail="capacity is not null and capacity < number of existing confirmed bookings")
            
    if "cancellation_deadline_hours" in update_data and update_data["cancellation_deadline_hours"] is not None:
        if update_data["cancellation_deadline_hours"] < 0:
            raise HTTPException(status_code=400, detail="cancellationDeadlineHours is not null and cancellationDeadlineHours < 0")
            
    return update_gym_class(db, c, **update_data)

def cancel_class_service(db: Session, current_user: Account, gym_class_id: int):
    c = get_gym_class_by_id(db, gym_class_id)
    if not c:
        raise HTTPException(status_code=404, detail="gym_class not found")
        
    profile = get_user_profile_by_account_id(db, current_user.id)
    if not profile or c.trainer_id != profile.id:
        raise HTTPException(status_code=403, detail="gym_class.trainer_id != caller profile id")
        
    if c.status != "Scheduled":
        raise HTTPException(status_code=409, detail="gym_class.status != Scheduled")
        
    c.status = "Cancelled"
    db.commit()
    db.refresh(c)
    
    now = datetime.now(timezone.utc)
    
    try:
        bookings = get_confirmed_bookings_by_class(db, gym_class_id)
        for b in bookings:
            update_booking_status(db, b, "Cancelled", now)
            create_in_app_notification(db, b.member_id, "Class booking cancelled due to class cancellation", "Class booking cancelled due to class cancellation")
            
        create_in_app_notification(db, profile.account_id, "notify_trainer_class_cancelled", "notify_trainer_class_cancelled")
        db.commit()
    except Exception:
        db.rollback()
        
    return {"id": c.id, "status": c.status, "message": "Class cancelled successfully"}

def complete_class_service(db: Session, current_user: Account, gym_class_id: int):
    c = get_gym_class_by_id(db, gym_class_id)
    if not c:
        raise HTTPException(status_code=404, detail="gym_class not found")
        
    profile = get_user_profile_by_account_id(db, current_user.id)
    if not profile or c.trainer_id != profile.id:
        raise HTTPException(status_code=403, detail="gym_class.trainer_id != caller profile id")
        
    if c.status != "Scheduled":
        raise HTTPException(status_code=409, detail="gym_class.status != Scheduled")
        
    c.status = "Completed"
    db.commit()
    db.refresh(c)
    
    return {"id": c.id, "status": c.status, "message": "Class completed successfully"}

def get_class_attendees_service(db: Session, current_user: Account, gym_class_id: int):
    c = get_gym_class_by_id(db, gym_class_id)
    if not c:
        raise HTTPException(status_code=404, detail="gym class does not exist")
        
    profile = get_user_profile_by_account_id(db, current_user.id)
    if not profile or c.trainer_id != profile.id:
        raise HTTPException(status_code=403, detail="trainer is not assigned as the trainer for this gym class")
        
    from backend.crud.booking import get_confirmed_attendees_for_class, count_confirmed_bookings
    
    attendees_data = get_confirmed_attendees_for_class(db, gym_class_id)
    confirmed_count = count_confirmed_bookings(db, gym_class_id)
    
    attendees = []
    for booking, user_profile in attendees_data:
        attendees.append({
            "booking_id": booking.id,
            "member_id": booking.member_id,
            "member_name": user_profile.full_name,
            "booked_at": booking.booked_at
        })
        
    return {
        "gym_class_id": gym_class_id,
        "remaining_capacity": c.capacity - confirmed_count,
        "attendees": attendees
    }

