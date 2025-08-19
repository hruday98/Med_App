from sqlalchemy import Column, ForeignKey, DateTime, String, Text
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
import uuid

from app.db.session import Base

class AdherenceLog(Base):
    __tablename__ = "adherence_logs"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4, index=True)
    dose_id = Column(UUID(as_uuid=True), ForeignKey("doses.id"), nullable=False, unique=True)
    medication_id = Column(UUID(as_uuid=True), ForeignKey("medications.id"), nullable=False)
    profile_id = Column(UUID(as_uuid=True), ForeignKey("profiles.id"), nullable=False)
    status = Column(String, nullable=False)  # taken, missed, skipped
    timestamp = Column(DateTime, nullable=False, index=True)
    notes = Column(Text, nullable=True)
    
    # Relationships
    dose = relationship("Dose", back_populates="adherence_log")
    medication = relationship("Medication", back_populates="adherence_logs")
    profile = relationship("Profile", back_populates="adherence_logs")