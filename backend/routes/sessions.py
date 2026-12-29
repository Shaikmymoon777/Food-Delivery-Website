from fastapi import APIRouter, Depends, HTTPException, status, Response
from sqlalchemy.orm import Session
from backend.database import get_db
from backend.schemas.session import SessionCreate, SessionOut
from backend.services.session import create_active_session, invalidate_session
from backend.utils.auth import get_current_user
from backend.models.account import Account

router = APIRouter(prefix="/api/sessions", tags=["sessions"])

@router.post("", response_model=SessionOut, status_code=status.HTTP_200_OK)
def login(request: SessionCreate, db: Session = Depends(get_db)):
    if not request.email or not request.password:
        raise HTTPException(status_code=400, detail="request.email is empty or request.password is empty")
    return create_active_session(db, request.email, request.password)

@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT, response_class=Response)
def logout(
    id: int,
    db: Session = Depends(get_db),
    current_user: Account = Depends(get_current_user)
):
    from backend.crud.session import get_session_by_id
    db_session = get_session_by_id(db, id)
    if not db_session:
        raise HTTPException(status_code=404, detail="session.id != path.id")
    if db_session.account_id != current_user.id:
        raise HTTPException(status_code=403, detail="session.account_id != caller.id")
    
    invalidate_session(db, id)
