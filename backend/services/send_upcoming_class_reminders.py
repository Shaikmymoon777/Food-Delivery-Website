from sqlalchemy.orm import Session
from datetime import datetime, timezone, timedelta
from backend.crud.gym_class import get_classes_in_reminder_window
from backend.integrations.push import send_upcoming_class_push_reminder
import logging

logger = logging.getLogger(__name__)

def send_upcoming_class_reminders_job(db: Session, now: datetime | None = None) -> dict:
    if now is None:
        now = datetime.now(timezone.utc)
    
    window_end = now + timedelta(minutes=15)
    
    classes = get_classes_in_reminder_window(db, now, window_end)
    
    processed = len(classes)
    sent = 0
    failed = 0
    
    for c in classes:
        try:
            send_upcoming_class_push_reminder(c.trainer_id)
            sent += 1
        except Exception as e:
            logger.error(f"Error sending reminder for class {c.id}: {e}")
            failed += 1
            
    return {
        "job": "send_upcoming_class_reminders",
        "processed": processed,
        "sent": sent,
        "failed": failed
    }
