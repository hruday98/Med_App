from sqlalchemy import Column, String, Integer, Float, ForeignKey, Text, Boolean
from sqlalchemy.dialects.postgresql import UUID, JSONB
from sqlalchemy.orm import relationship
import uuid

from app.db.session import Base

class Medication(Base):
    __tablename__ = "medications"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4, index=True)
    name = Column(String, nullable=False, index=True)
    dosage = Column(String, nullable=False)
    dosage_unit = Column(String, nullable=False)
    medication_type = Column(String, nullable=False)  # pill, liquid, injection, etc.
    instructions = Column(Text, nullable=True)
    notes = Column(Text, nullable=True)
    color = Column(String, nullable=True)  # Hex color code
    icon = Column(String, nullable=True)  # Icon identifier
    refill_reminder = Column(Boolean, default=False)
    refill_reminder_days = Column(Integer, nullable=True)
    current_quantity = Column(Float, nullable=True)
    refill_quantity = Column(Float, nullable=True)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)
    profile_id = Column(UUID(as_uuid=True), ForeignKey("profiles.id"), nullable=False)
    
    # Relationships
    user = relationship("User", back_populates="medications")
    profile = relationship("Profile", back_populates="medications")
    schedules = relationship("Schedule", back_populates="medication", cascade="all, delete-orphan")
    adherence_logs = relationship("AdherenceLog", back_populates="medication", cascade="all, delete-orphan")