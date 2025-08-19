from sqlalchemy import Column, String, Integer, Float, ForeignKey, Time, Boolean, Date
from sqlalchemy.dialects.postgresql import UUID, ARRAY, JSONB
from sqlalchemy.orm import relationship
import uuid

from app.db.session import Base

class Schedule(Base):
    __tablename__ = "schedules"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4, index=True)
    medication_id = Column(UUID(as_uuid=True), ForeignKey("medications.id"), nullable=False)
    schedule_type = Column(String, nullable=False)  # daily, specific_days, interval, as_needed
    days_of_week = Column(ARRAY(Integer), nullable=True)  # 0-6 for Sunday-Saturday
    interval_days = Column(Integer, nullable=True)  # For interval schedules
    start_date = Column(Date, nullable=False)
    end_date = Column(Date, nullable=True)
    times = Column(ARRAY(Time), nullable=False)
    dose_quantity = Column(Float, nullable=False)
    dose_unit = Column(String, nullable=False)
    active = Column(Boolean, default=True)
    
    # Relationships
    medication = relationship("Medication", back_populates="schedules")
    doses = relationship("Dose", back_populates="schedule", cascade="all, delete-orphan")