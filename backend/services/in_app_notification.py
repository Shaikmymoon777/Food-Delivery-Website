from sqlalchemy.orm import Session
from backend.crud.in_app_notification import get_in_app_notifications_by_user_id
from backend.models.account import Account

def get_in_app_notifications_service(db: Session, current_user: Account):
    return get_in_app_notifications_by_user_id(db, current_user.id)
