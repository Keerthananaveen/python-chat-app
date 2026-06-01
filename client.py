import socket
import threading

# Server configuration
HOST = '127.0.0.1'
PORT = 5000

# Create client socket
client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Connect to server
client.connect((HOST, PORT))

# Enter username
username = input("Choose your username: ")


# Receive messages from server
def receive():

    while True:

        try:
            message = client.recv(1024).decode()

            if message == 'USERNAME':
                client.send(username.encode())

            else:
                print(message)

        except:
            print("An error occurred!")
            client.close()
            break


# Send messages to server
def write():

    while True:

        message = f"{username}: {input('')}"

        client.send(message.encode())


# Receive thread
receive_thread = threading.Thread(target=receive)
receive_thread.start()

# Write thread
write_thread = threading.Thread(target=write)
write_thread.start()