
from fastapi import APIRouter, WebSocket, WebSocketDisconnect

from app.services.connection_manager import manager

router = APIRouter()


@router.websocket("/ws/{client_id}")
async def websocket_endpoint(
    websocket: WebSocket,
    client_id: str
):
    await manager.connect(client_id, websocket)

    try:
        while True:

            message = await websocket.receive_text()

            await manager.send_message(
                client_id,
                f"Message received from {client_id}: {message}"
            )

    except WebSocketDisconnect:
        manager.disconnect(client_id)
