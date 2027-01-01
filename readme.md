# WebSockets for beginners

A terminal chat between a server and a client, written twice so you can see what WebSockets do for you.

![The chat running in two terminals](screenshot/image.png)

- `chat/` uses plain sockets. You handle message lengths and partial reads yourself.
- `asynchronous_test/` does the same with the `websockets` library.

## Run it

```bash
git clone https://github.com/PhidLarkson/websockets-for-beginners.git
cd websockets-for-beginners
pip install -r requirements.txt
```

Open two terminals in `chat/` (or `asynchronous_test/`):

```bash
python server.py
python client.py
```

Type in the client, then answer in the server. Type `!e` to quit.

## License

[MIT](LICENSE)
