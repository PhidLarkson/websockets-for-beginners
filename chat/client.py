# The other side of server.py. It uses the same header-then-text messages.
import socket

from config.config import ADDR, BREAK
from server import receive, send


def main():
    print(f"[CONNECTING TO {ADDR[0]}]")
    with socket.create_connection(ADDR) as client:
        print(f'Type "{BREAK}" to quit')
        while True:
            message = input("Enter message: ")
            if not message:
                print("Message cannot be empty")
                continue
            send(client, message)
            if message == BREAK:
                break
            reply = receive(client)
            if reply is None:
                print("The server has gone")
                break
            print("Response:", reply)


if __name__ == "__main__":
    try:
        main()
    except ConnectionRefusedError:
        print("No server found. Start server.py first.")
    except KeyboardInterrupt:
        print()
