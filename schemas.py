# schemas.py
# This defines the JSON format expected from biometric device
"""
Pydantic is a Python library used for:
validating input data
converting input JSON into Python objects
ensuring correct data types
FastAPI uses Pydantic to safely receive data from biometric devices.
schemas.py → defines input format
"""
from datetime import datetime
from pydantic import BaseModel
class BiometricPush(BaseModel):
    employeeNoString: str
    name: str
    credentialID: str
    verifyMode: str
    timestamp: datetime 