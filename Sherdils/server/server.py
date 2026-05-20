import socket
import threading


HOST = "127.0.0.1"
PORT = 6666


# username -> socket
clients = {}


# =========================
# SEND TO SPECIFIC USER
# =========================

def send_to_target(target_user, message):

    if target_user in clients:

        try:
            clients[target_user].send(message)

        except:
            remove_client(target_user)


# =========================
# REMOVE CLIENT
# =========================

def remove_client(username):

    if username in clients:

        clients[username].close()

        del clients[username]

        print(f"[DISCONNECTED] {username}")


# =========================
# HANDLE CLIENT
# =========================

def handle_client(client, username):

    while True:

        try:

            # sender|receiver|msg|time
            message = client.recv(4096)

            decoded = message.decode()

            sender, receiver, encrypted_msg, time = decoded.split("|")

            print(f"[MESSAGE] {sender} -> {receiver}")

            # Send ONLY to target
            send_to_target(receiver, message)

        except:

            remove_client(username)

            break


# =========================
# RECEIVE CONNECTIONS
# =========================

def receive_connections():

    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    server.setsockopt(
        socket.SOL_SOCKET,
        socket.SO_REUSEADDR,
        1
    )

    server.bind((HOST, PORT))

    server.listen()

    print(f"[SERVER STARTED] {HOST}:{PORT}")

    while True:

        client, address = server.accept()

        print(f"[CONNECTED] {address}")

        # First message = username
        username = client.recv(1024).decode()

        clients[username] = client

        print(f"[USERNAME] {username}")

        thread = threading.Thread(
            target=handle_client,
            args=(client, username)
        )

        thread.start()


# =========================
# START SERVER
# =========================

if __name__ == "__main__":

    receive_connections()