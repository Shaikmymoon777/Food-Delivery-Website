from sqlalchemy.orm import Session
from backend.models.session import Session as DBSession

def create_session(db: Session, account_id: int, token: str, expires_at) -> DBSession:
    db_session = DBSession(
        account_id=account_id,
        token=token,
        expires_at=expires_at
    )
    db.add(db_session)
    db.commit()
    db.refresh(db_session)
    return db_session

def get_session_by_token(db: Session, token: str) -> DBSession | None:
    return db.query(DBSession).filter(DBSession.token == token).first()

def get_session_by_id(db: Session, session_id: int) -> DBSession | None:
    return db.query(DBSession).filter(DBSession.id == session_id).first()

def delete_session(db: Session, session_id: int):
    db_session = get_session_by_id(db, session_id)
    if db_session:
        db.delete(db_session)
        db.commit()

def delete_expired_sessions(db: Session, now) -> int:
    expired = db.query(DBSession).filter(DBSession.expires_at <= now).all()
    count = len(expired)
    for session in expired:
        db.delete(session)
    db.commit()
    return count
