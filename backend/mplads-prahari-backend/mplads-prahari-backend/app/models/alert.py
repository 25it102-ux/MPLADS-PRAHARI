from sqlalchemy import Column, Integer, String, Text, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime
from app.database import Base

class Alert(Base):
    __tablename__ = "alerts"
    id = Column(Integer, primary_key=True)
    project_id = Column(Integer, ForeignKey("projects.id"), nullable=True)
    alert_type = Column(String(80), nullable=False)
    severity = Column(String(20), default="MEDIUM")
    message = Column(Text, default="")
    status = Column(String(30), default="OPEN")
    created_at = Column(DateTime, default=datetime.utcnow)
    project = relationship("Project", back_populates="alerts")
