from sqlalchemy import Column, ForeignKey, DateTime, Boolean
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
import uuid

from app.db.session import Base

class Dose(Base):
    __tablename__ = "doses"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4, index=True)
    schedule_id = Column(UUID(as_uuid=True), ForeignKey("schedules.id"), nullable=False)
    scheduled_time = Column(DateTime, nullable=False, index=True)
    is_taken = Column(Boolean, default=False)
    taken_time = Column(DateTime, nullable=True)
    is_skipped = Column(Boolean, default=False)
    skipped_time = Column(DateTime, nullable=True)
    is_snoozed = Column(Boolean, default=False)
    snoozed_time = Column(DateTime, nullable=True)
    snoozed_until = Column(DateTime, nullable=True)
    
    # Relationships
    schedule = relationship("Schedule", back_populates="doses")
    adherence_log = relationship("AdherenceLog", back_populates="dose", uselist=False, cascade="all, delete-orphan")