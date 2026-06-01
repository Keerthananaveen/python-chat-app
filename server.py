import socket
import threading

# Server configuration
HOST = '127.0.0.1'   # localhost
PORT = 5000

# Create server socket
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Bind socket to host and port
server.bind((HOST, PORT))

# Start listening
server.listen()

print(f"[SERVER STARTED] Listening on {HOST}:{PORT}")

# List to store connected clients
clients = []

# List to store usernames
usernames = []


# Broadcast message to all clients
def broadcast(message):
    for client in clients:
        client.send(message)


# Handle individual client
def handle_client(client):

    while True:
        try:
            # Receive message
            message = client.recv(1024)

            # Send message to all clients
            broadcast(message)

        except:
            # Remove and close client
            index = clients.index(client)

            clients.remove(client)
            client.close()

            username = usernames[index]
            usernames.remove(username)

            broadcast(f"{username} left the chat!".encode())

            print(f"{username} disconnected")

            break


# Receive connections
def receive():

    while True:

        # Accept connection
        client, address = server.accept()

        print(f"Connected with {str(address)}")

        # Ask for username
        client.send("USERNAME".encode())

        username = client.recv(1024).decode()

        usernames.append(username)
        clients.append(client)

        print(f"Username is {username}")

        broadcast(f"{username} joined the chat!".encode())

        client.send("Connected to server!".encode())

        # Start handling thread
        thread = threading.Thread(target=handle_client, args=(client,))
        thread.start()


receive()