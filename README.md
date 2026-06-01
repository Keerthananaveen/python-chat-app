# Multi-Threaded Python Chat Room

A simple real-time chat application using Python's `socket` and `threading` libraries.

## Features
* Multiple clients can connect simultaneously.
* Real-time message broadcasting.
* Simple terminal-based UI.

### Project Structure
```plaintext
python-chat-app/
├── server.py
├── client.py
├── .gitignore
└── README.md        
```
## How to Run
1. **Start the Server:**
   ```bash
   python server.py
   ```
2. Start the Clients:
  - Open new terminal windows and run:
    ```Bash
    python client.py
    ```
## Technical Overview
This application is built on a Client-Server Architecture using a centralized hub model. It utilizes the Transmission Control Protocol (TCP) to ensure reliable data delivery.

### Networking Details
- Protocol: TCP (SOCK_STREAM)

- IP Version: IPv4 (AF_INET)

- Architecture: Centralized Server / Multiple Clients

- Concurrency: Multi-threading (One thread per client connection)

### Threading Model
The server and client both utilize Python’s threading module to handle asynchronous operations:

Server Side: * Main Thread: Listens for and accepts new incoming connections via server.accept().

Worker Threads: For every connected client, a dedicated thread is spawned to run handle_client(). This prevents one slow user from blocking the entire chat.

Client Side:

Receive Thread: Continuously listens for incoming data from the server.

Write Thread: Waits for user keyboard input (input()) without freezing the UI, allowing the user to see new messages while they type.

### Message Flow Logic
- Handshake: Upon connection, the server sends a specific keyword (USERNAME).

- Authentication: The client recognizes the keyword and responds with the chosen alias.

- Broadcasting: The server maintains a list of active socket objects. When it receives a message from one client, it iterates through the clients list and sends the message to everyone except (optionally) the sender.

- Error Handling: The try-except blocks manage "graceful degradation." If a client closes their terminal, the server catches the exception, removes the client from the list, and notifies others that the user has left.

---

## 🖥️ Sample Output

To test the application, run the server first, then open multiple terminal windows to run the clients.

### 1. Server Terminal

The server initializes the socket and monitors connections/disconnections.

```text
[SERVER STARTED] Listening on 127.0.0.1:5000
Connected with ('127.0.0.1', 54321)
Username is Alice
Connected with ('127.0.0.1', 54322)
Username is Bob
Bob disconnected

```

### 2. Client Terminal (User: Alice)

Alice joins and can see her own messages and Bob's messages.

```text
Choose your username: Alice
Connected to server!
Alice joined the chat!
Bob joined the chat!
Alice: Hey Bob!
Bob: Hi Alice, how is the server running?
Alice: Smoothly!
Bob left the chat!

```

### 3. Client Terminal (User: Bob)

Bob joins later, interacts, and then closes his connection.

```text
Choose your username: Bob
Connected to server!
Bob joined the chat!
Alice: Hey Bob!
Bob: Hi Alice, how is the server running?
Alice: Smoothly!

```

---

## 📊 Logic Flow Diagram

To visualize how the data moves between your `server.py` and `client.py`, refer to this flow:

### Technical Note on the Output

* **Blocking I/O:** Notice that the `input('')` in your `write()` function blocks that specific thread, but because of the **Receive Thread**, the client can still print incoming messages from the server even while the user is mid-sentence.
* **Encoding:** All string data seen in the output is converted using `.encode('ascii')` or `.encode('utf-8')` before transmission, as sockets only communicate in raw bytes.
---

## Demo
![Chat App Demo](screenshots/demo.png)