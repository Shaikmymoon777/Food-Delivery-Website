from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from backend.crud.user_profile import (
    get_user_profile_by_account_id,
    get_user_profile_by_id,
    create_user_profile,
    update_user_profile
)
from backend.crud.account import get_account_by_id
from backend.models.account import Account
from backend.models.user_profile import UserProfile

def create_profile(db: Session, current_user: Account, full_name: str, phone_number: str | None) -> UserProfile:
    if not full_name:
        raise HTTPException(status_code=400, detail="request.fullName is empty")
    
    existing_profile = get_user_profile_by_account_id(db, current_user.id)
    if existing_profile:
        raise HTTPException(status_code=409, detail="user_profile.account_id == caller.id")
    
    return create_user_profile(db, current_user.id, full_name, phone_number)

def get_profile(db: Session, current_user: Account, profile_id: int) -> dict:
    profile = get_user_profile_by_id(db, profile_id)
    if not profile:
        raise HTTPException(status_code=404, detail="user_profile.id != path.id")
    
    if profile.account_id != current_user.id:
        raise HTTPException(status_code=403, detail="user_profile.account_id != caller.id")
    
    account = get_account_by_id(db, profile.account_id)
    
    return {
        "id": profile.id,
        "account_id": profile.account_id,
        "full_name": profile.full_name,
        "email": account.email,
        "phone_number": profile.phone_number,
        "role": account.role
    }

def update_profile(db: Session, current_user: Account, profile_id: int, full_name: str | None, phone_number: str | None) -> dict:
    profile = get_user_profile_by_id(db, profile_id)
    if not profile:
        raise HTTPException(status_code=404, detail="user_profile.id != path.id")
    
    if profile.account_id != current_user.id:
        raise HTTPException(status_code=403, detail="user_profile.account_id != caller.id")
    
    if full_name == "":
        raise HTTPException(status_code=400, detail="request.fullName is empty string")
    
    updated_profile = update_user_profile(db, profile, full_name, phone_number)
    account = get_account_by_id(db, updated_profile.account_id)
    
    return {
        "id": updated_profile.id,
        "account_id": updated_profile.account_id,
        "full_name": updated_profile.full_name,
        "email": account.email,
        "phone_number": updated_profile.phone_number,
        "role": account.role
    }
