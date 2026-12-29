from sqlalchemy.orm import Session
from backend.models.user_profile import UserProfile

def get_user_profile_by_account_id(db: Session, account_id: int) -> UserProfile | None:
    return db.query(UserProfile).filter(UserProfile.account_id == account_id).first()

def get_user_profile_by_id(db: Session, profile_id: int) -> UserProfile | None:
    return db.query(UserProfile).filter(UserProfile.id == profile_id).first()

def create_user_profile(db: Session, account_id: int, full_name: str, phone_number: str | None) -> UserProfile:
    db_profile = UserProfile(
        account_id=account_id,
        full_name=full_name,
        phone_number=phone_number
    )
    db.add(db_profile)
    db.commit()
    db.refresh(db_profile)
    return db_profile

def update_user_profile(db: Session, profile: UserProfile, full_name: str | None, phone_number: str | None) -> UserProfile:
    if full_name is not None:
        profile.full_name = full_name
    if phone_number is not None:
        profile.phone_number = phone_number
    db.commit()
    db.refresh(profile)
    return profile
