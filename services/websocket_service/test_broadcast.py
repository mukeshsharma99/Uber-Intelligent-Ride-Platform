
import asyncio
import websockets


async def rider_client():
    async with websockets.connect(
        "ws://127.0.0.1:8005/ws/rider_101"
    ) as websocket:

        print("Rider connected")

        await websocket.send("Hello from Rider")

        response = await websocket.recv()

        print("Rider received:", response)


async def driver_client():
    async with websockets.connect(
        "ws://127.0.0.1:8005/ws/driver_101"
    ) as websocket:

        print("Driver connected")

        response = await websocket.recv()

        print("Driver received:", response)


async def main():
    await asyncio.gather(
        rider_client(),
        driver_client()
    )


asyncio.run(main())
