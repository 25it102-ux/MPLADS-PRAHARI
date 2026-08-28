from sqlalchemy import Column, Integer, String, Text, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime
from app.database import Base

class Evidence(Base):
    __tablename__ = "evidence"
    id = Column(Integer, primary_key=True)
    project_id = Column(Integer, ForeignKey("projects.id"), nullable=False, index=True)
    finding = Column(String(500), nullable=False)
    evidence_text = Column(Text, default="")
    comparison = Column(Text, default="")
    severity = Column(String(20), default="MEDIUM")
    recommended_action = Column(Text, default="")
    previous_hash = Column(String(64), default="")
    current_hash = Column(String(64), default="")
    timestamp = Column(DateTime, default=datetime.utcnow)
    project = relationship("Project", back_populates="evidence")
