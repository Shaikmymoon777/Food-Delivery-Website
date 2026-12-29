from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey
from sqlalchemy.sql import func
from backend.database import Base

class GymClass(Base):
    __tablename__ = 'gym_classes'
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    description = Column(String, nullable=True)
    trainer_id = Column(Integer, ForeignKey('user_profiles.id'), nullable=False)
    start_time = Column(DateTime(timezone=True), nullable=False)
    duration_minutes = Column(Integer, nullable=False)
    capacity = Column(Integer, nullable=False)
    cancellation_deadline_hours = Column(Float, nullable=False)
    status = Column(String, nullable=False, default='Scheduled')
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
