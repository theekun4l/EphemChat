from fastapi import WebSocket,FastAPI,WebSocketDisconnect
from Room_manager import manager
from fastapi.middleware.cors import CORSMiddleware
from datetime import datetime
from pydantic import BaseModel

class RoomRequest(BaseModel):
    room_code: str


app =  FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://127.0.0.1:3000",
                   "https://ephemchat-frontend.onrender.com"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post('/create-room')

def create_room():
    code = manager.create_room()
    return {'room_code':code}

@app.post('/join-room')
def join_room(room_code: RoomRequest):
    if manager.can_join_room(room_code.room_code):
        return {
    "success": True,
    "room_code": room_code.room_code
}
    else:
        return {
    "success": False,
    "message": "Room not found"
}



@app.websocket("/ws/{room_code}")

async def websocket_endpoint(websocket: WebSocket,room_code: str):
    if manager.can_join_room(room_code):
        await websocket.accept()
        
        users = manager.rooms[room_code]['users']
        user_id = f"user{len(users) + 1}"
        users[user_id] = websocket
        if len(users) == 2:
            await manager.broadcast(room_code, {
                        "type": "presence",
                        "status": "joined"
    })

        try:
            while True:
                data = await websocket.receive_text()
                payload = {
                    'type':'message',
                    'sender':user_id,
                    'message':data, 
                    'time': datetime.now().strftime("%H:%M")
                }
                manager.rooms[room_code]['messages'].append(payload)
                await manager.broadcast(room_code,payload)
                
        except WebSocketDisconnect:
            print(f"{user_id} disconnected from {room_code}")
            print("Before destruction:", manager.rooms.keys())

            await manager.leave_room(room_code)

        print("After destruction:", manager.rooms.keys())

    else:
        await websocket.close(code=1008)
