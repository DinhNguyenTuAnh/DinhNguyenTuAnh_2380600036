
import asyncio
import websockets


async def connect_to_server():
    uri = "ws://localhost:8888/ws"

    async with websockets.connect(uri) as websocket:
        print("Connected to WebSocket server")

        while True:
            message = await websocket.recv()
            print("Received fruit:", message)


if __name__ == "__main__":
    asyncio.run(connect_to_server())
