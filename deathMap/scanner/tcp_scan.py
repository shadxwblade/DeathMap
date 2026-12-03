import socket

def scan_tcp(ip, port):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.settimeout(1)
        result = sock.connect_ex((ip, port))
        sock.close()

    if result == 0:
        return True
    else:
        return False
