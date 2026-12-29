from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.sql import func
from backend.database import Base

class InAppNotification(Base):
    __tablename__ = 'in_app_notifications'
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey('accounts.id'), nullable=False)
    title = Column(String, nullable=False)
    content = Column(String, nullable=False)
    status = Column(String, nullable=False, default='unread')
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
