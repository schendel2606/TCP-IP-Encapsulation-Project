import socket
import threading

HOST = '127.0.0.1'
PORT = 6666

def receive_handler(sock):
    """Continuously listens for messages from the server in a separate thread."""
    while True:
        try:
            message = sock.recv(1024).decode('utf-8')
            if message:
                print(f"\n{message}")
                print("Message (User:Content): ", end="", flush=True)
            else:
                break
        except OSError:
            break

def start_client():
    """Connects to the server and manages user input for messaging."""
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    try:
        client.connect((HOST, PORT))
        
        # Identity registration [cite: 53]
        username = input("Enter your unique username: ")
        client.send(username.encode('utf-8'))

        # Start background thread for real-time incoming messages [cite: 56]
        threading.Thread(target=receive_handler, args=(client,), daemon=True).start()

        print("Connected. Type 'quit' to exit.")
        while True:
            # User input for routing messages [cite: 53]
            msg_input = input("Message (User:Content): ")
            if msg_input.lower() == 'quit':
                break
            client.send(msg_input.encode('utf-8'))

    except Exception as e:
        print(f"Connection error: {e}")
    finally:
        client.close()

if __name__ == "__main__":
    start_client()