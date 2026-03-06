"""
main.py → handles API
FastAPI → to create backend API server
Depends → to inject database connection automatically
Session → to communicate with PostgreSQL
WebSocketDisconnect →detects when HR closes dashboard
Why needed:
FastAPI needs Session to:insert attendance data,read attendance data
Without Session → cannot talk to PostgreSQL.
main.py handles:HTTP request from biometric device
Example:POST /biometric/push. Device sends request → main.py receives → crud.py saves

Flow:Device → main.py → crud.py → PostgreSQL

Biometric Device
    ↓
main.py receives POST
    ↓
crud.py saves to PostgreSQL
    ↓
websocket.py sends real-time update
    ↓
HR Dashboard sees instantly
"""
import asyncio
from fastapi.responses import FileResponse
from fastapi import FastAPI, Depends, WebSocket, WebSocketDisconnect
from sqlalchemy.orm import Session
from db import engine, SessionLocal, Base
#This imports your database configuration.Meaning:• engine → connects to PostgreSQL,• SessionLocal → creates DB session,• Base → used to create tables
from schemas import BiometricPush
import crud
from websocket import manager
Base.metadata.create_all(bind=engine)#This creates database tables automatically.If table doesn't exist → it creates
app = FastAPI(title="Biometric System")
#Creates database connection safely.Creates database connection safely.Request comes->Open DB connection->Use connection->Close connection
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
# Biometric push endpoint
@app.post("/biometric/push")
async def receive_biometric(data: BiometricPush, db: Session = Depends(get_db)):#This function runs automatically when biometric device sends data.Device calls this fun.Device sends to your FastAPI:request comes to this function:receive_biometric()
    #db: Session = Depends(get_db),This gives database connection.Without this, you cannot save attendance.
    print("API HIT - Data Received:", data)
    attendance = crud.save_attendance(db, data)
    formatted_time = attendance.timestamp.strftime("%d-%m-%Y %I:%M:%S %p")
    # Send real-time update via WebSocket
    message = {
        "employee": attendance.username,
        "timestamp": formatted_time,
    }
    print("API HIT - Data Received:", data)
    print("API HIT - Formatted Time:", formatted_time)
    # Send real-time update
    await manager.broadcast(message)
    return message
# WebSocket endpoint for HR dashboard
@app.websocket("/ws/attendance")
async def websocket_endpoint(websocket: WebSocket):
    await manager.connect(websocket)
    try:
        while True:
            await asyncio.sleep(1000)  # Keep connection alive
    except WebSocketDisconnect:
        manager.disconnect(websocket)
@app.get("/")
async def serve_dashboard():
    return FileResponse("hr_dashboard.html")        