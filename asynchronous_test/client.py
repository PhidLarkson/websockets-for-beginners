import asyncio

import websockets

URI = "ws://127.0.0.1:5056"


async def main():
    async with websockets.connect(URI) as websocket:
        print('Type "!e" to quit')
        while (message := await asyncio.to_thread(input, "Enter message: ")) != "!e":
            if message:
                await websocket.send(message)
                print("Response:", await websocket.recv())


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except OSError:
        print("No server found. Start server.py first.")
    except KeyboardInterrupt:
        print()
