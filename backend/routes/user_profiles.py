from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from backend.database import get_db
from backend.schemas.user_profile import (
    UserProfileCreate,
    UserProfileUpdate,
    UserProfileOut,
    UserProfileWithRoleOut
)
from backend.services.user_profile import (
    create_profile,
    get_profile,
    update_profile
)
from backend.utils.auth import get_current_user
from backend.models.account import Account

router = APIRouter(prefix="/api/user_profiles", tags=["user_profiles"])

@router.post("", response_model=UserProfileOut, status_code=status.HTTP_201_CREATED)
def create_user_profile_route(
    request: UserProfileCreate,
    db: Session = Depends(get_db),
    current_user: Account = Depends(get_current_user)
):
    return create_profile(db, current_user, request.full_name, request.phone_number)

@router.get("/{id}", response_model=UserProfileWithRoleOut, status_code=status.HTTP_200_OK)
def get_user_profile_route(
    id: int,
    db: Session = Depends(get_db),
    current_user: Account = Depends(get_current_user)
):
    return get_profile(db, current_user, id)

@router.patch("/{id}", response_model=UserProfileWithRoleOut, status_code=status.HTTP_200_OK)
def update_user_profile_route(
    id: int,
    request: UserProfileUpdate,
    db: Session = Depends(get_db),
    current_user: Account = Depends(get_current_user)
):
    return update_profile(db, current_user, id, request.full_name, request.phone_number)
