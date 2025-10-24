import socket
import argparse

def echo_server(host="0.0.0.0", port=6060):
    """
    This function runs a simple TCP echo server.
    It receives data from a client and sends the same data back.
    Used to test TCP connections.
    
    """

    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.bind((host, port))
    server_socket.listen(1)

    print(f"Echo Server listening on {host}:{port}...")
    conn, addr = server_socket.accept()
    print(f"Connected by {addr}")

    while True:
        data = conn.recv(1024)
        if not data:
            print("Client disconnected.")
            break

        message = data.decode("utf-8", errors="replace")
        print(f"Received: {message}")

        conn.sendall(message.encode("utf-8"))
        print(f"Echoed: {message}")

    conn.close()
    server_socket.close()

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Simple TCP Echo Server")
    parser.add_argument("--host", default="0.0.0.0", help="Host address to bind (default: 0.0.0.0)")
    parser.add_argument("--port", type=int, default=12345, help="Port to listen on (default: 12345)")
    args = parser.parse_args()
    echo_server(args.host, args.port)
