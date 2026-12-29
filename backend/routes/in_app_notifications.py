from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from backend.database import get_db
from backend.schemas.in_app_notification import InAppNotificationOut
from backend.utils.auth import get_current_user
from backend.models.account import Account
from backend.services.in_app_notification import get_in_app_notifications_service

router = APIRouter(prefix='/api/in_app_notifications', tags=['in_app_notifications'])

@router.get('', response_model=list[InAppNotificationOut], status_code=status.HTTP_200_OK)
def get_in_app_notifications_route(db: Session=Depends(get_db), current_user: Account=Depends(get_current_user)):
    return get_in_app_notifications_service(db, current_user)
