import socket
from datetime import datetime

def chat_client(host='localhost', port=5050):
    """
    This function runs the chat client.
    It connects to the chat server, sends user messages,
    receives replies, and displays them on the screen.
    All messages are also saved into the chat_log.txt file.
    
    """
    try:
        client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        client.connect((host, port))
        print(f"Connected to {host}:{port}")

        with open("chat_log.txt", "a") as log:
            log.write(f"\nChat started {datetime.now()}\n")
            while True:
                msg = input("Client: ")
                ts = datetime.now().strftime("[%H:%M:%S]")
                client.sendall(msg.encode())
                log.write(f"{ts} Client: {msg}\n")

                reply = client.recv(1024).decode()
                if not reply:
                    break
                print(f"Server: {reply}")
                log.write(f"{ts} Server: {reply}\n")

            log.write(f"Chat ended {datetime.now()}\n")

    except KeyboardInterrupt:
        print("\nChat interrupted by user.")
        with open("chat_log.txt", "a") as log:
            log.write(f"Chat interrupted {datetime.now()}\n")

    finally:
        client.close()
        print("Chat ended.")

if __name__ == "__main__":
    chat_client()