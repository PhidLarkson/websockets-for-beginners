# A chat server built on plain sockets.
# Every message is sent in two parts: its length in a 64-byte header, then the text.
import socket
import threading

from config.config import ADDR, BREAK, FORMAT, HEADER


def receive_exactly(conn, size):
    """A socket may hand over a message in pieces, so keep reading until it is complete."""
    data = b""
    while len(data) < size:
        piece = conn.recv(size - len(data))
        if not piece:
            return None  # the other side has gone
        data += piece
    return data


def receive(conn):
    header = receive_exactly(conn, HEADER)
    if header is None:
        return None
    message = receive_exactly(conn, int(header.decode(FORMAT)))
    return None if message is None else message.decode(FORMAT)


def send(conn, text):
    message = text.encode(FORMAT)
    conn.sendall(str(len(message)).encode(FORMAT).ljust(HEADER) + message)


def handle_client(conn, addr, reply=input):
    print(f"[NEW CONNECTION] {addr}")
    with conn:
        while True:
            message = receive(conn)
            if message is None or message == BREAK:
                break
            print(f"{addr}: {message}")
            send(conn, reply("Say something: "))
    print(f"[DISCONNECTED] {addr}")


def start():
    with socket.create_server(ADDR) as server:
        print(f"[LISTENING] Server is listening on {ADDR[0]}:{ADDR[1]}")
        while True:
            conn, addr = server.accept()
            threading.Thread(target=handle_client, args=(conn, addr), daemon=True).start()


if __name__ == "__main__":
    try:
        start()
    except KeyboardInterrupt:
        print("\nServer has been shut down")
