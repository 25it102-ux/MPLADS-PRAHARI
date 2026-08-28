from sqlalchemy import Column, Integer, Float, String, ForeignKey, Text
from sqlalchemy.orm import relationship
from app.database import Base

class RiskScore(Base):
    __tablename__ = "risk_scores"
    id = Column(Integer, primary_key=True)
    project_id = Column(Integer, ForeignKey("projects.id"), unique=True, nullable=False)
    score = Column(Float, default=0)
    level = Column(String(20), default="LOW")
    factors_json = Column(Text, default="[]")
    project = relationship("Project", back_populates="risk_score")
