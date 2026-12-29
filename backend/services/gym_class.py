from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from datetime import datetime, timezone
from backend.crud.gym_class import create_gym_class, get_gym_class_by_id, get_gym_classes, update_gym_class
from backend.crud.user_profile import get_user_profile_by_account_id, get_user_profile_by_id
from backend.models.account import Account

from sqlalchemy import text

def get_confirmed_bookings_count(db: Session, gym_class_id: int) -> int:
    try:
        result = db.execute(
            text("SELECT COUNT(*) FROM bookings WHERE gym_class_id = :gym_class_id AND status = 'Confirmed'"),
            {"gym_class_id": gym_class_id}
        ).scalar()
        return result or 0
    except Exception:
        return 0

def create_class_service(db: Session, current_user: Account, name: str, description: str | None, start_time: datetime, duration_minutes: int, capacity: int, cancellation_deadline_hours: float):
    if capacity < 1:
        raise HTTPException(status_code=400, detail="capacity < 1")
    if cancellation_deadline_hours < 0:
        raise HTTPException(status_code=400, detail="cancellationDeadlineHours < 0 or cancellationDeadlineHours is null")
    if start_time <= datetime.now(timezone.utc):
        raise HTTPException(status_code=400, detail="startTime <= current_time")
    
    profile = get_user_profile_by_account_id(db, current_user.id)
    if not profile:
        raise HTTPException(status_code=404, detail="Profile not found")
        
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
        confirmed_bookings = get_confirmed_bookings_count(db, gym_class_id)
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
        members = db.execute(
            text("SELECT member_id FROM bookings WHERE gym_class_id = :gym_class_id AND status = 'Confirmed'"),
            {"gym_class_id": gym_class_id}
        ).fetchall()
        
        db.execute(
            text("UPDATE bookings SET status = 'Cancelled', cancelled_at = :now WHERE gym_class_id = :gym_class_id AND status = 'Confirmed'"),
            {"now": now, "gym_class_id": gym_class_id}
        )
        
        db.execute(
            text("INSERT INTO in_app_notifications (user_id, title, content, created_at) VALUES (:user_id, :title, :content, :created_at)"),
            {
                "user_id": profile.account_id,
                "title": "notify_trainer_class_cancelled",
                "content": "notify_trainer_class_cancelled",
                "created_at": now
            }
        )
        
        for member in members:
            db.execute(
                text("INSERT INTO in_app_notifications (user_id, title, content, created_at) VALUES (:user_id, :title, :content, :created_at)"),
                {
                    "user_id": member[0],
                    "title": "class_booking_cancelled_due_to_class_cancellation",
                    "content": "class_booking_cancelled_due_to_class_cancellation",
                    "created_at": now
                }
            )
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
