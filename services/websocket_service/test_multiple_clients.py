
import asyncio
import websockets


async def connect_client(client_id):

    uri = f"ws://127.0.0.1:8005/ws/{client_id}"

    async with websockets.connect(uri) as websocket:

        print(f"{client_id} connected")

        await websocket.send(f"Hello from {client_id}")

        response = await websocket.recv()

        print(f"{client_id} received: {response}")


async def main():

    await asyncio.gather(
        connect_client("rider_101"),
        connect_client("rider_102"),
        connect_client("driver_201"),
        connect_client("driver_202")
    )


asyncio.run(main())

