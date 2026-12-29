from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from backend.database import Base

class Booking(Base):
    __tablename__ = "bookings"

    id = Column(Integer, primary_key=True, index=True)
    gym_class_id = Column(Integer, ForeignKey("gym_classes.id"), nullable=False)
    member_id = Column(Integer, ForeignKey("accounts.id"), nullable=False)
    status = Column(String, nullable=False, default="Confirmed")
    booked_at = Column(DateTime(timezone=True), nullable=False)
    cancelled_at = Column(DateTime(timezone=True), nullable=True)
