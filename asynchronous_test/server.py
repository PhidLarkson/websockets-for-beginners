# The same chat with real WebSockets. The library handles message lengths for us.
import asyncio

import websockets

HOST, PORT = "127.0.0.1", 5056


async def handle_client(websocket):
    print("[NEW CONNECTION]")
    async for message in websocket:
        print("Client:", message)
        # input() would freeze everyone else, so it runs in its own thread
        await websocket.send(await asyncio.to_thread(input, "Say something: "))
    print("[DISCONNECTED]")


async def main():
    async with websockets.serve(handle_client, HOST, PORT):
        print(f"[LISTENING] ws://{HOST}:{PORT}")
        await asyncio.Future()  # run until Ctrl+C


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\nServer has been shut down")
