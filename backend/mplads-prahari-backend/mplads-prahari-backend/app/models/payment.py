from sqlalchemy import Column, Integer, String, Float, Date, ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base

class Payment(Base):
    __tablename__ = "payments"
    id = Column(Integer, primary_key=True)
    project_id = Column(Integer, ForeignKey("projects.id"), nullable=False, index=True)
    vendor_id = Column(Integer, ForeignKey("vendors.id"), nullable=True, index=True)
    amount = Column(Float, nullable=False)
    payment_date = Column(Date, nullable=True)
    reference = Column(String(100), index=True)
    project = relationship("Project", back_populates="payments")
    vendor = relationship("Vendor", back_populates="payments")
