from sqlalchemy import Column, String, Boolean, ForeignKey, Date
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
import uuid

from app.db.session import Base

class Profile(Base):
    __tablename__ = "profiles"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4, index=True)
    name = Column(String, nullable=False)
    date_of_birth = Column(Date, nullable=True)
    gender = Column(String, nullable=True)
    avatar = Column(String, nullable=True)  # URL or path to avatar image
    is_primary = Column(Boolean, default=False)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)
    
    # Relationships
    user = relationship("User", back_populates="profiles")
    medications = relationship("Medication", back_populates="profile", cascade="all, delete-orphan")
    adherence_logs = relationship("AdherenceLog", back_populates="profile", cascade="all, delete-orphan")