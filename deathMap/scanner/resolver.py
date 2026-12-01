import socket
from scanner.validator import check_ip

def resolve_target(target):
    if check_ip(target):
        return target
    else:
        try:
            domain_ip = socket.gethostbyname(target)
            return domain_ip
        except socket.gaierror:
            return None