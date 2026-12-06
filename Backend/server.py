from fastapi import WebSocket,FastAPI,WebSocketDisconnect
from Room_manager import manager
from fastapi.middleware.cors import CORSMiddleware

app =  FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://127.0.0.1:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post('/create-room')

def create_room():
    code = manager.create_room()
    return {'room_code':code}

@app.websocket("/ws/{room_code}")

async def websocket_endpoint(websocket: WebSocket,room_code: str):
    if manager.can_join_room(room_code):
        await websocket.accept()
        manager.rooms[room_code]['users'].append(websocket)
        try:
            while True:
                data = await websocket.receive_text()
                await websocket.send_text(f"Message text was: {data}")

        except WebSocketDisconnect:
            await manager.leave_room(room_code)

    else:
        await websocket.close(code=1008)
