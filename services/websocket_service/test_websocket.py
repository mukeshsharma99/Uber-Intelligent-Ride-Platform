import asyncio
import websockets

async def test_websocket():
    uri = "ws://127.0.0.1:8005/ws/rider_101"

    async with websockets.connect(uri) as websocket:
        print("Connected successfully!")

        await websocket.send("Hello from Rider")

        response = await websocket.recv()

        print("Server response:", response)

asyncio.run(test_websocket())