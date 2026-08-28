from sqlalchemy import Column, Integer, String, Float, ForeignKey, Text, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime
from app.database import Base

class Anomaly(Base):
    __tablename__ = "anomalies"
    id = Column(Integer, primary_key=True)
    project_id = Column(Integer, ForeignKey("projects.id"), nullable=False, index=True)
    anomaly_type = Column(String(80), nullable=False)
    score = Column(Float, default=0)
    severity = Column(String(20), default="MEDIUM")
    reason = Column(Text, default="")
    status = Column(String(40), default="POTENTIAL_IRREGULARITY")
    created_at = Column(DateTime, default=datetime.utcnow)
    project = relationship("Project", back_populates="anomalies")
