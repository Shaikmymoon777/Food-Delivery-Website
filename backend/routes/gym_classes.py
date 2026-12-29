from fastapi import APIRouter, Depends, status, Query
from sqlalchemy.orm import Session
from datetime import datetime
from backend.database import get_db
from backend.utils.auth import get_current_user, require_trainer
from backend.models.account import Account
from backend.schemas.gym_class import GymClassCreate, GymClassUpdate, GymClassOut, GymClassDetailOut, GymClassStatusResponse, GymClassAttendeesOut
from backend.services.gym_class import create_class_service, get_classes_service, get_class_by_id_service, update_class_service, cancel_class_service, complete_class_service, get_class_attendees_service

router = APIRouter(prefix='/api/gym_classes', tags=['gym_classes'])

@router.post('', response_model=GymClassOut, status_code=status.HTTP_201_CREATED)
def create_gym_class_route(request: GymClassCreate, db: Session=Depends(get_db), current_user: Account=Depends(require_trainer)):
    return create_class_service(
        db, 
        current_user, 
        request.name, 
        request.description, 
        request.start_time, 
        request.duration_minutes, 
        request.capacity, 
        request.cancellation_deadline_hours
    )

@router.get('', response_model=list[GymClassDetailOut], status_code=status.HTTP_200_OK)
def get_gym_classes_route(
    start_date: datetime | None = Query(None, alias='startDate'), 
    end_date: datetime | None = Query(None, alias='endDate'), 
    db: Session = Depends(get_db), 
    current_user: Account = Depends(get_current_user)
):
    return get_classes_service(db, start_date, end_date)

@router.get('/{id}', response_model=GymClassDetailOut, status_code=status.HTTP_200_OK)
def get_gym_class_route(id: int, db: Session=Depends(get_db), current_user: Account=Depends(get_current_user)):
    return get_class_by_id_service(db, id)

@router.patch('/{id}', response_model=GymClassOut, status_code=status.HTTP_200_OK)
def update_gym_class_route(id: int, request: GymClassUpdate, db: Session=Depends(get_db), current_user: Account=Depends(require_trainer)):
    update_data = request.model_dump(exclude_unset=True)
    return update_class_service(db, current_user, id, update_data)

@router.post('/{id}/cancel', response_model=GymClassStatusResponse, status_code=status.HTTP_200_OK)
def cancel_gym_class_route(id: int, db: Session=Depends(get_db), current_user: Account=Depends(require_trainer)):
    return cancel_class_service(db, current_user, id)

@router.post('/{id}/complete', response_model=GymClassStatusResponse, status_code=status.HTTP_200_OK)
def complete_gym_class_route(id: int, db: Session=Depends(get_db), current_user: Account=Depends(require_trainer)):
    return complete_class_service(db, current_user, id)

@router.get('/{id}/attendees', response_model=GymClassAttendeesOut, status_code=status.HTTP_200_OK)
def get_class_attendees_route(id: int, db: Session=Depends(get_db), current_user: Account=Depends(require_trainer)):
    return get_class_attendees_service(db, current_user, id)

