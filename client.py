import socket
import threading

HOST = '127.0.0.1'
PORT = 6666

def receive_handler(sock):
    """Continuously listens for messages from the server in a separate thread."""
    while True:
        try:
            data = sock.recv(1024)
            if not data:
                print("\n[Server disconnected]")
                break
            message = data.decode('utf-8', errors='replace')
            print(f"\n{message}")
        except OSError:
            break

def start_client():
    """Connects to the server and manages user input for messaging."""
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    try:
        client.connect((HOST, PORT))

        # Force a non-empty username (strip whitespace)
        while True:
            username = input("Enter your unique username: ").strip()
            if username:
                break
            print("Username cannot be empty.")

        client.send(username.encode('utf-8'))

        # Start background thread for incoming messages
        threading.Thread(target=receive_handler, args=(client,), daemon=True).start()

        print("Connected. Type 'quit' to exit.")
        while True:
            msg_input = input("Message (TargetUser:Content): ").strip()
            if not msg_input:
                continue
            if msg_input.lower() == 'quit':
                break

            #quick format hint (doesn't block sending)
            if ":" not in msg_input:
                print("Tip: Use 'TargetUsername:MessageContent' format.")
                continue

            client.send(msg_input.encode('utf-8'))

    except Exception as e:
        print(f"Connection error: {e}")
    finally:
        try:
            client.shutdown(socket.SHUT_RDWR)
        except Exception:
            pass
        client.close()

if __name__ == "__main__":
    start_client()
