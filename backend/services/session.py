from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from datetime import datetime, timedelta, timezone
import uuid
import jwt
from backend.config import settings
from backend.crud.account import get_account_by_email
from backend.crud.session import create_session, delete_session, delete_expired_sessions
from backend.services.account import verify_password

def create_active_session(db: Session, email: str, password: str):
    email = email.strip().lower()
    account = get_account_by_email(db, email)
    if not account or not verify_password(password, account.password_hash):
        raise HTTPException(status_code=401, detail="credentials do not match any account")
    
    if account.status == "Deactivated":
        raise HTTPException(status_code=409, detail="account.status == Deactivated")
    
    expires_at = datetime.now(timezone.utc) + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode = {"sub": str(account.id), "exp": expires_at, "jti": str(uuid.uuid4())}
    token = jwt.encode(to_encode, settings.SECRET_KEY, algorithm=settings.ALGORITHM)
    
    db_session = create_session(db, account.id, token, expires_at)
    
    return {
        "id": db_session.id,
        "account_id": account.id,
        "token": token,
        "role": account.role,
        "created_at": db_session.created_at,
        "expires_at": db_session.expires_at
    }

def invalidate_session(db: Session, session_id: int):
    delete_session(db, session_id)

def clean_expired_sessions_job(db: Session, now: datetime | None = None) -> dict:
    if now is None:
        now = datetime.now(timezone.utc)
    processed = delete_expired_sessions(db, now)
    return {
        "job": "clean_expired_sessions",
        "processed": processed,
        "sent": 0,
        "failed": 0
    }
