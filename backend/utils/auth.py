from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.orm import Session
from backend.database import get_db
from backend.crud.session import get_session_by_token
from backend.crud.account import get_account_by_id
from backend.models.account import Account
from datetime import datetime, timezone

security = HTTPBearer(auto_error=False)

def get_current_user(
    credentials: HTTPAuthorizationCredentials | None = Depends(security),
    db: Session = Depends(get_db)
) -> Account:
    if not credentials:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="caller is not authenticated",
            headers={"WWW-Authenticate": "Bearer"},
        )
    token = credentials.credentials
    db_session = get_session_by_token(db, token)
    if not db_session:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="caller is not authenticated",
            headers={"WWW-Authenticate": "Bearer"},
        )
    if db_session.expires_at < datetime.now(timezone.utc):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="caller is not authenticated",
            headers={"WWW-Authenticate": "Bearer"},
        )
    account = get_account_by_id(db, db_session.account_id)
    if not account:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="caller is not authenticated",
            headers={"WWW-Authenticate": "Bearer"},
        )
    return account

def require_trainer(current_user: Account = Depends(get_current_user)) -> Account:
    if current_user.role != "trainer":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="caller.role != trainer"
        )
    return current_user
