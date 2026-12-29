from sqlalchemy.orm import Session
from backend.models.in_app_notification import InAppNotification

def create_in_app_notification(db: Session, user_id: int, title: str, content: str) -> InAppNotification:
    db_notification = InAppNotification(
        user_id=user_id,
        title=title,
        content=content,
        status="unread"
    )
    db.add(db_notification)
    db.commit()
    db.refresh(db_notification)
    return db_notification

def get_in_app_notifications_by_user_id(db: Session, user_id: int) -> list[InAppNotification]:
    return db.query(InAppNotification).filter(InAppNotification.user_id == user_id).order_by(InAppNotification.id.asc()).all()
