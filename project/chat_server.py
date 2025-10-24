import socket
from datetime import datetime

def chat_server(host='localhost', port=5050):
    """
    This function runs the chat server.
    It receives messages from the client,
    shows them on the screen, and sends a reply back.
    All messages are logged into chat_log.txt with timestamps.
    """
    try:
        server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        server.bind((host, port))
        server.listen(1)
        print(f"Server listening on {host}:{port}...")

        conn, addr = server.accept()
        print(f"Connected with {addr}")

        with open("chat_log.txt", "a") as log:
            log.write(f"\nChat started {datetime.now()}\n")
            while True:
                msg = conn.recv(1024).decode()
                if not msg:
                    break
                ts = datetime.now().strftime("[%H:%M:%S]")
                print(f"Client: {msg}")
                log.write(f"{ts} Client: {msg}\n")

                reply = input("Server: ")
                conn.sendall(reply.encode())
                log.write(f"{ts} Server: {reply}\n")

            log.write(f"Chat ended {datetime.now()}\n")

    except KeyboardInterrupt:
        print("\nChat interrupted by user.")
        with open("chat_log.txt", "a") as log:
            log.write(f"Chat interrupted {datetime.now()}\n")

    finally:
        try:
            conn.close()
        except:
            pass
        server.close()
        print("Chat ended.")

if __name__ == "__main__":
    chat_server()