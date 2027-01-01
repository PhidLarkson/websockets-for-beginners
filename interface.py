# A small menu that opens the chat server and client in their own windows (GNOME).
import subprocess
import sys
from pathlib import Path

CHAT = Path(__file__).parent / "chat"


def open_window(script):
    subprocess.Popen(["gnome-terminal", f"--working-directory={CHAT}", "--", sys.executable, script])


if __name__ == "__main__":
    print("Type 'run' to start the server, 'chat' to open a client, or 'quit'.")
    while (command := input("$ ").strip()) != "quit":
        if command == "run":
            open_window("server.py")
        elif command == "chat":
            open_window("client.py")
        else:
            print("Use run, chat or quit")
