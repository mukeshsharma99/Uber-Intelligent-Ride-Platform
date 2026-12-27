
from fastapi import WebSocket, WebSocketDisconnect


class ConnectionManager:

    def __init__(self):
        self.active_connections: dict[str, WebSocket] = {}

    async def connect(self, client_id: str, websocket: WebSocket):
        await websocket.accept()

        self.active_connections[client_id] = websocket

        print(f"Client connected: {client_id}")

    def disconnect(self, client_id: str):
        if client_id in self.active_connections:
            del self.active_connections[client_id]

            print(f"Client disconnected: {client_id}")

    async def send_message(self, client_id: str, message: str):

        websocket = self.active_connections.get(client_id)

        if websocket:
            await websocket.send_text(message)

    async def broadcast(self, message: str):

        disconnected_clients = []

        for client_id, websocket in list(self.active_connections.items()):

            try:
                await websocket.send_text(message)

            except (WebSocketDisconnect, RuntimeError):
                disconnected_clients.append(client_id)

        for client_id in disconnected_clients:
            self.disconnect(client_id)


manager = ConnectionManager()
