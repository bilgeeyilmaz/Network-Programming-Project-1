import socket
import time
import select

def set_options(s, timeout=3, rcvbuf=65536, sndbuf=65536, blocking=True, reuse=True):
    """
    Sets basic socket options such as timeout,
    buffer sizes, blocking mode, and address reuse.
    
    """
    if reuse:
        s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        s.setsockopt(socket.SOL_SOCKET, socket.SO_RCVBUF, int(rcvbuf))
        s.setsockopt(socket.SOL_SOCKET, socket.SO_SNDBUF, int(sndbuf))
        s.settimeout(None if timeout is None else float(timeout))
        s.setblocking(blocking)

def show_options(s):
    print("timeout:", s.gettimeout())
    print("rcvbuf:", s.getsockopt(socket.SOL_SOCKET, socket.SO_RCVBUF))
    print("sndbuf:", s.getsockopt(socket.SOL_SOCKET, socket.SO_SNDBUF))
    print("blocking:", s.getblocking())
    print("reuseaddr:", s.getsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR))

def try_connect(host, port, timeout=3, blocking=True):
    """
    Tries to connect to a given host and port.
    Prints whether the connection was successful or failed.
    
    """
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    try:
        set_options(s, timeout=timeout, blocking=blocking)
        show_options(s)

        if blocking:
            s.connect((host, port))
        else:
            # non-blocking connection
            err = s.connect_ex((host, port))
            if err not in (0, 115, 10035):
                raise OSError(err, "connect_ex failed")
            _, w, _ = select.select([], [s], [], timeout)
            if not w:
                raise socket.timeout()
            so_err = s.getsockopt(socket.SOL_SOCKET, socket.SO_ERROR)
            if so_err != 0:
                raise OSError(so_err, "SO_ERROR after select")

        print("connected to", host, port)
    except socket.timeout:
        print("timeout error")
    except ConnectionRefusedError:
        print("connection refused")
    except socket.gaierror:
        print("address error")
    except OSError as e:
        print("os error:", e)
    finally:
        s.close()

def reuse_server(port=8282, timeout=5):
    """
    Demonstrates how the SO_REUSEADDR socket option works.
    Starts a simple server that echoes any received data back to the client.

    """
    srv = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    try:
        before = srv.getsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR)
        set_options(srv, timeout=timeout)
        after = srv.getsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR)
        print("SO_REUSEADDR:", before, "->", after)
        srv.bind(("", port))
        srv.listen(5)
        print("listening on port", port)
        while True:
            try:
                c, a = srv.accept()
                data = c.recv(1024)
                if data:
                    c.sendall(data)
                c.close()
            except socket.timeout:
                print("accept timeout")
    except KeyboardInterrupt:
        pass
    finally:
        srv.close()
        print("server closed")

def demo_errors():
    tests = [
        ("localhost", 1, 2, True),
        ("10.255.255.1", 65000, 1, True),
        ("no.such.host.invalid", 80, 2, True)
    ]
    for h, p, t, b in tests:
        print("test:", h, p)
        try_connect(h, p, timeout=t, blocking=b)
        print("time:", time.strftime("%H:%M:%S"))
        print()

def interactive():
    """
    A small interactive function that asks the user
    for host, port, and connection options, then tries to connect.

    """
    h = input("host [example.com]: ") or "example.com"
    p = int(input("port [80]: ") or 80)
    t = input("timeout (blank=none): ").strip()
    nb = input("non-blocking? (y/N): ").lower() == "y"
    timeout = None if t == "" else float(t)
    try_connect(h, p, timeout=timeout, blocking=not nb)

def test_socket_error_handling():
    interactive()

if __name__ == "__main__":
    reuse_server()