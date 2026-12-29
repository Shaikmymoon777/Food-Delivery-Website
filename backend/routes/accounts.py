from fastapi import APIRouter, Depends, HTTPException, status, Response
from sqlalchemy.orm import Session
from backend.database import get_db
from backend.schemas.account import (
    AccountRegister, AccountTrainer, AccountUpdate,
    PasswordResetRequest, PasswordResetResponse,
    ChangePasswordRequest, ChangePasswordResponse,
    AccountOut, AccountReactivateRequest, AccountStatusResponse
)
from backend.services.account import (
    register_account, provision_trainer, update_account,
    reset_password, change_password, deactivate_account, reactivate_account
)
from backend.utils.auth import get_current_user, require_trainer
from backend.models.account import Account

router = APIRouter(prefix="/api/accounts", tags=["accounts"])

@router.post("/register", response_model=AccountOut, status_code=status.HTTP_201_CREATED)
def register(request: AccountRegister, db: Session = Depends(get_db)):
    if not request.email or not request.password:
        raise HTTPException(status_code=400, detail="request.email is empty or request.password is empty")
    return register_account(db, request.email, request.password)

@router.post("/trainer", response_model=AccountOut, status_code=status.HTTP_201_CREATED)
def create_trainer(
    request: AccountTrainer,
    db: Session = Depends(get_db),
    current_user: Account = Depends(require_trainer)
):
    if not request.email or not request.password:
        raise HTTPException(status_code=400, detail="request.email is empty or request.password is empty")
    return provision_trainer(db, request.email, request.password)

@router.patch("/{id}", response_model=AccountOut, status_code=status.HTTP_200_OK)
def update_account_route(
    id: int,
    request: AccountUpdate,
    db: Session = Depends(get_db),
    current_user: Account = Depends(get_current_user)
):
    from backend.crud.account import get_account_by_id
    account = get_account_by_id(db, id)
    if not account:
        raise HTTPException(status_code=404, detail="account.id != path.id")
    if account.id != current_user.id:
        raise HTTPException(status_code=403, detail="account.id != caller.id")

    if request.email == "":
        raise HTTPException(status_code=400, detail="request.email is empty string")
    
    return update_account(db, account, request.email)

@router.post("/password-reset", response_model=PasswordResetResponse, status_code=status.HTTP_200_OK)
def request_password_reset(request: PasswordResetRequest, db: Session = Depends(get_db)):
    if not request.email:
        raise HTTPException(status_code=400, detail="request.email is empty")
    return reset_password(db, request.email)

@router.post("/{id}/change-password", response_model=ChangePasswordResponse, status_code=status.HTTP_200_OK)
def change_password_route(
    id: int,
    request: ChangePasswordRequest,
    db: Session = Depends(get_db),
    current_user: Account = Depends(get_current_user)
):
    from backend.crud.account import get_account_by_id
    account = get_account_by_id(db, id)
    if not account:
        raise HTTPException(status_code=404, detail="account.id != path.id")
    if account.id != current_user.id:
        raise HTTPException(status_code=403, detail="account.id != caller.id")
    
    return change_password(db, account, request.current_password, request.new_password)

@router.post("/{id}/deactivate", response_model=AccountStatusResponse, status_code=status.HTTP_200_OK)
def deactivate_account_route(
    id: int,
    db: Session = Depends(get_db),
    current_user: Account = Depends(get_current_user)
):
    from backend.crud.account import get_account_by_id
    account = get_account_by_id(db, id)
    if not account:
        raise HTTPException(status_code=404, detail="account.id != path.id")
    if account.id != current_user.id:
        raise HTTPException(status_code=403, detail="account.id != caller.id")
    
    return deactivate_account(db, account)

@router.post("/reactivate", response_model=AccountStatusResponse, status_code=status.HTTP_200_OK)
def reactivate_account_route(
    request: AccountReactivateRequest,
    db: Session = Depends(get_db)
):
    if not request.email or not request.password:
        raise HTTPException(status_code=400, detail="request.email is empty or request.password is empty")
    
    return reactivate_account(db, request.email, request.password)
