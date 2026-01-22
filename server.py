import socket
import threading

# Server configuration constants
HOST = '127.0.0.1'
PORT = 6666
MAX_CLIENTS = 5  # Requirement: handle at least 5 clients 

# Thread-safe dictionary to map usernames to their respective sockets [cite: 54]
clients = {}

def handle_client(client_socket, address):
    """Handles the lifecycle of a single connected client."""
    username = None
    try:
        # Initial handshake: Receive unique username [cite: 53]
        username = client_socket.recv(1024).decode('utf-8')
        if not username:
            return
        
        clients[username] = client_socket
        print(f"[+] User '{username}' connected from {address}")
        client_socket.send(f"Welcome {username}! Use 'Target:Message' to chat.".encode('utf-8'))

        while True:
            # Listen for incoming messages [cite: 56]
            data = client_socket.recv(1024).decode('utf-8')
            if not data:
                break
            
            # Route message based on 'TargetUser:Message' format [cite: 53]
            if ":" in data:
                target_user, content = data.split(":", 1)
                target_user = target_user.strip()
                
                if target_user in clients:
                    # Forward message to the requested destination [cite: 52]
                    clients[target_user].send(f"[{username}]: {content}".encode('utf-8'))
                else:
                    client_socket.send(f"Error: User '{target_user}' is offline.".encode('utf-8'))
            else:
                client_socket.send("Usage: 'Username:Message'".encode('utf-8'))

    except (ConnectionResetError, BrokenPipeError):
        # Handle unexpected client disconnections [cite: 66]
        print(f"[-] {username} disconnected unexpectedly.")
    finally:
        # Cleanup on disconnection
        if username in clients:
            del clients[username]
        client_socket.close()

def start_server():
    """Initializes the TCP server and begins listening for connections."""
    # Use standard TCP Sockets as required [cite: 47, 59]
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind((HOST, PORT))
    server.listen(MAX_CLIENTS)
    print(f"[*] Server initialized on {HOST}:{PORT}")

    while True:
        # Accept new connection and delegate to a background thread [cite: 62]
        client_sock, addr = server.accept()
        thread = threading.Thread(target=handle_client, args=(client_sock, addr))
        thread.start()

if __name__ == "__main__":
    start_server()