from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from app.database import Base

class Agency(Base):
    __tablename__ = "agencies"
    id = Column(Integer, primary_key=True)
    name = Column(String(200), nullable=False, index=True)
    state = Column(String(100), index=True)
    district = Column(String(100), index=True)
    projects = relationship("Project", back_populates="agency")
    vendors = relationship("Vendor", back_populates="agency")
