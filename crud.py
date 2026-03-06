#crud.py → handles database.crud.py keeps database logic separate.
#Saving attendance into PostgreSQL database,Retrieving attendance from database
#crud.py talks directly to database.main.py talks to crud.py.
from sqlalchemy.orm import Session
#Session is used to communicate with database.Without Session → cannot save or read data.
from models import BiometricAttendance
from datetime import datetime
def save_attendance(db:Session,data):
#function saves attendance record into database.db → database connection,data → biometric device 
    current_time = datetime.now().replace(microsecond=0)
    attendance=BiometricAttendance(
        username=data.name,
        credential_id=data.credentialID,
        verification_mode=data.verifyMode,        
        timestamp=current_time
    )
    db.add(attendance)#Adds it to database session.Still not permanently saved.
    db.commit()#permanently saves
    db.refresh(attendance)
    return attendance
def get_attendance(db:Session): 
    return db.query(BiometricAttendance).order_by(BiometricAttendance.timestamp.desc()).limit(100).all()