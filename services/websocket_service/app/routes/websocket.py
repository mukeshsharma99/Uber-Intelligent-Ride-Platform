
from fastapi import APIRouter, WebSocket, WebSocketDisconnect

router = APIRouter()


@router.websocket("/ws/{client_id}")
async def websocket_endpoint(
    websocket: WebSocket,
    client_id: str
):
    await websocket.accept()

    print(f"Client connected: {client_id}")

    try:
        while True:
            message = await websocket.receive_text()

            await websocket.send_text(
                f"Message received from {client_id}: {message}"
            )

    except WebSocketDisconnect:
        print(f"Client disconnected: {client_id}")
