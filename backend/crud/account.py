from sqlalchemy.orm import Session
from backend.models.account import Account

def get_account_by_email(db: Session, email: str) -> Account | None:
    return db.query(Account).filter(Account.email == email).first()

def get_account_by_id(db: Session, account_id: int) -> Account | None:
    return db.query(Account).filter(Account.id == account_id).first()

def count_accounts(db: Session) -> int:
    return db.query(Account).count()

def create_account(db: Session, email: str, password_hash: str, role: str) -> Account:
    db_account = Account(
        email=email,
        password_hash=password_hash,
        role=role,
        is_active=True,
        status="Active"
    )
    db.add(db_account)
    db.commit()
    db.refresh(db_account)
    return db_account

def update_account_status(db: Session, account: Account, status: str) -> Account:
    account.status = status
    if status == "Deactivated":
        account.is_active = False
    elif status == "Active":
        account.is_active = True
    db.commit()
    db.refresh(account)
    return account
