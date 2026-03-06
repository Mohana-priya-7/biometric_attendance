# This file defines database table structure
#models.py → defines tables
from sqlalchemy import Column,String,DateTime,Integer
from db import Base
class BiometricAttendance(Base):
    __tablename__ = "biometric_attendance"
    id = Column(Integer, primary_key=True, autoincrement=True, index=True)
    username = Column(String, nullable=False)
    credential_id = Column(String, nullable=False)
    timestamp = Column(DateTime, nullable=False)
    verification_mode = Column(String, nullable=False)