#With WebSocket:Attendance appears instantly without refresh.WebSocket pushes live update to HR.
import json
from fastapi import WebSocket
from typing import List
class ConnectionManager:
    def __init__(self):#This runs when class is created.
        self.active_connections: List[WebSocket] = []
        #This list stores all connected HR dashboards.
        # Example:active_connections =[ HR Chrome browser,HR Edge browser,HR Mobile browser]
        #Because when biometric sends attendance, server must send update to ALL HR screens.to • HR laptop,• HR desktop,• HR mobile->All instantly.
    async def connect(self, websocket: WebSocket):#This runs when HR dashboard connects.Runs when HR opens dashboard.
        await websocket.accept()#Without this, connection rejected.Connection becomes active.
        self.active_connections.append(websocket)#Adds HR dashboard to list.Now server knows HR dashboard is connected.
    def disconnect(self, websocket: WebSocket):#Runs when HR closes browser.Example:HR closes Chrome.Server removes it from list.
        self.active_connections.remove(websocket)#Removes disconnected browser.
    async def broadcast(self, message: dict):#Broadcast = send message to ALL connected HR dashboards.Server sends this to:• HR laptop,• HR desktop,• HR mobile
        print("Active connections:", len(self.active_connections))
        print("Sending message:", message)
        for connection in self.active_connections:
            await connection.send_text(json.dumps(message))
manager = ConnectionManager()