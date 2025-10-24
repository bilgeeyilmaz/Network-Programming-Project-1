import socket
import argparse

def echo_client(host="127.0.0.1", port=6060):
    """
    This function runs a simple TCP Echo Client.
    It connects to the echo server, sends messages,
    and prints the server’s response.
    
    """
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    try:
        client_socket.connect((host, port))
        print(f"Connected to {host}:{port}")

        while True:
            message = input("Enter message (or type 'exit' to quit): ").strip()
            if message.lower() == "exit":
                print("Closing connection.")
                break

            client_socket.sendall(message.encode("utf-8"))
            response = client_socket.recv(1024).decode("utf-8", errors="replace")
            print(f"Server echoed: {response}")

            if message == response:
                print("Connection successful, data matches.")
            else:
                print("Data mismatch.")

    except ConnectionRefusedError:
        print("Error: Unable to connect to the server. Make sure it is running.")
    except Exception as e:
        print(f"Error: {e}")
    finally:
        client_socket.close()

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Simple TCP Echo Client")
    parser.add_argument("--host", default="127.0.0.1", help="Server address (default: 127.0.0.1)")
    parser.add_argument("--port", type=int, default=12345, help="Server port (default: 12345)")
    args = parser.parse_args()
    echo_client(args.host, args.port)
