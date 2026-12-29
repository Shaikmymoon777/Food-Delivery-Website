from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from passlib.context import CryptContext
from backend.crud.account import get_account_by_email, count_accounts, create_account as crud_create_account, update_account_status
from backend.models.account import Account
from backend.integrations.email import (
    send_trainer_invitation_notification,
    send_password_reset_link,
    send_password_changed_notification,
    send_account_deactivated_notification
)

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def get_password_hash(password: str) -> str:
    return pwd_context.hash(password)

def verify_password(plain_password: str, hashed_password: str) -> bool:
    return pwd_context.verify(plain_password, hashed_password)

def register_account(db: Session, email: str, password: str) -> Account:
    email = email.strip().lower()
    existing = get_account_by_email(db, email)
    if existing:
        raise HTTPException(status_code=409, detail="account.email == request.email")
    
    count = count_accounts(db)
    role = "trainer" if count == 0 else "member"
    
    hashed = get_password_hash(password)
    return crud_create_account(db, email, hashed, role)

def provision_trainer(db: Session, email: str, password: str) -> Account:
    email = email.strip().lower()
    existing = get_account_by_email(db, email)
    if existing:
        raise HTTPException(status_code=409, detail="account.email == request.email")
    
    hashed = get_password_hash(password)
    account = crud_create_account(db, email, hashed, "trainer")
    send_trainer_invitation_notification(email)
    return account

def update_account(db: Session, account: Account, new_email: str | None) -> Account:
    if new_email is not None:
        new_email = new_email.strip().lower()
        existing = get_account_by_email(db, new_email)
        if existing and existing.id != account.id:
            raise HTTPException(status_code=409, detail="account.email == request.email")
        account.email = new_email
        db.commit()
        db.refresh(account)
    return account

def reset_password(db: Session, email: str):
    email = email.strip().lower()
    account = get_account_by_email(db, email)
    if not account:
        raise HTTPException(status_code=404, detail="account not found for given email")
    
    send_password_reset_link(email)
    return {"message": "Password reset link sent"}

def change_password(db: Session, account: Account, current_password: str, new_password: str):
    if not verify_password(current_password, account.password_hash) or not new_password:
        raise HTTPException(status_code=400, detail="currentPassword does not match or newPassword is invalid")
    
    account.password_hash = get_password_hash(new_password)
    db.commit()
    db.refresh(account)
    
    send_password_changed_notification(account.email)
    return {"id": account.id, "message": "Password changed successfully"}

def deactivate_account(db: Session, account: Account):
    if account.status != "Active":
        raise HTTPException(status_code=409, detail="account.status != Active")
    
    update_account_status(db, account, "Deactivated")
    send_account_deactivated_notification(account.email)
    
    if account.role == "trainer":
        from backend.crud.user_profile import get_user_profile_by_account_id
        from backend.services.gym_class import cancel_class_service
        from datetime import datetime, timezone
        profile = get_user_profile_by_account_id(db, account.id)
        if profile:
            from backend.crud.gym_class import get_upcoming_classes_by_trainer
            upcoming_classes = get_upcoming_classes_by_trainer(db, profile.id, datetime.now(timezone.utc))
            for c in upcoming_classes:
                try:
                    cancel_class_service(db, account, c.id)
                except Exception:
                    pass
    
    return {"id": account.id, "status": "Deactivated", "message": "Account deactivated successfully"}

def reactivate_account(db: Session, email: str, password: str):
    email = email.strip().lower()
    account = get_account_by_email(db, email)
    if not account:
        raise HTTPException(status_code=404, detail="account not found for given email")
    
    if not verify_password(password, account.password_hash):
        raise HTTPException(status_code=401, detail="credentials do not match")
    
    if account.status != "Deactivated":
        raise HTTPException(status_code=409, detail="account.status != Deactivated")
    
    update_account_status(db, account, "Active")
    
    return {"id": account.id, "status": "Active", "message": "Account reactivated successfully"}
