from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base

class Vendor(Base):
    __tablename__ = "vendors"
    id = Column(Integer, primary_key=True)
    name = Column(String(200), nullable=False, index=True)
    state = Column(String(100), index=True)
    district = Column(String(100), index=True)
    agency_id = Column(Integer, ForeignKey("agencies.id"), nullable=True)
    agency = relationship("Agency", back_populates="vendors")
    projects = relationship("Project", back_populates="vendor", foreign_keys="Project.vendor_id")
    payments = relationship("Payment", back_populates="vendor")
