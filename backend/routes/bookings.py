from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from backend.database import get_db
from backend.models.account import Account
from backend.utils.auth import get_current_user
from backend.schemas.booking import BookingCreate, BookingOut, BookingCancelOut, BookingListOut
from backend.services.booking import book_class_service, get_member_bookings_service, cancel_booking_service

router = APIRouter(prefix="/api/bookings", tags=["bookings"])

@router.post("", response_model=BookingOut, status_code=201)
def create_booking_route(request: BookingCreate, db: Session = Depends(get_db), current_user: Account = Depends(get_current_user)):
    return book_class_service(db, current_user, request.gym_class_id)

@router.get("", response_model=list[BookingListOut], status_code=200)
def get_bookings_route(memberId: int | None = Query(None), db: Session = Depends(get_db), current_user: Account = Depends(get_current_user)):
    return get_member_bookings_service(db, current_user, memberId)

@router.post("/{id}/cancel", response_model=BookingCancelOut, status_code=200)
def cancel_booking_route(id: int, db: Session = Depends(get_db), current_user: Account = Depends(get_current_user)):
    return cancel_booking_service(db, current_user, id)
