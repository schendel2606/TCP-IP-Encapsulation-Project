import socket
import threading

HOST = '127.0.0.1'
PORT = 6666
MAX_CLIENTS = 5

clients = {}
clients_lock = threading.Lock()  # Protects the shared 'clients' dictionary

def handle_client(client_socket, address):
    username = None
    try:
        # Receive username
        username = client_socket.recv(1024).decode('utf-8').strip()
        if not username:
            return

        # Register username safely + enforce uniqueness
        with clients_lock:
            if username in clients:
                client_socket.send(f"Error: Username '{username}' already in use.".encode('utf-8'))
                return
            clients[username] = client_socket

        print(f"[+] User '{username}' connected from {address}")
        client_socket.send(f"Welcome {username}! Use 'Target:Message' to chat.".encode('utf-8'))

        while True:
            data = client_socket.recv(1024).decode('utf-8')
            if not data:
                break

            if ":" in data:
                target_user, content = data.split(":", 1)
                target_user = target_user.strip()

                # Lookup target safely (copy socket ref under lock)
                with clients_lock:
                    target_sock = clients.get(target_user)

                if target_sock:
                    target_sock.send(f"[{username}]: {content}".encode('utf-8'))
                else:
                    client_socket.send(f"Error: User '{target_user}' is offline.".encode('utf-8'))
            else:
                client_socket.send("Usage: 'Username:Message'".encode('utf-8'))

    except (ConnectionResetError, BrokenPipeError):
        print(f"[-] {username} disconnected unexpectedly.")
    finally:
        if username:
            with clients_lock:
                clients.pop(username, None)
        client_socket.close()

def start_server():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind((HOST, PORT))
    server.listen(MAX_CLIENTS)
    print(f"[*] Server initialized on {HOST}:{PORT}")

    while True:
        client_sock, addr = server.accept()
        print("[+] Connection accepted from", addr)

        threading.Thread(target=handle_client, args=(client_sock, addr), daemon=True).start()

if __name__ == "__main__":
    start_server()
