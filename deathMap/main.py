from scanner.resolver import resolve_target
from scanner.tcp_scan import scan_tcp

def get_port():
    while True:
        try:
            port = int(input("Enter digit from 1 to 65535: "))
            if 1 <= port <= 65535:
                break
            print("Error: digit must be in range from 1 to 65535")
        except ValueError:
            print("Error: enter correct whole digit")
    return port

def get_target():
    while True:
        target = input("Enter target: ").strip()

        resolved_ip = resolve_target(target)

        if resolved_ip is not None:
            print(f"Target: {resolved_ip}")
            return resolved_ip
        else:
            print("[ERROR] Unable to resolve target")

ip = get_target()
port = get_port()

result = scan_tcp(ip, port)
if result == True:
    print("Port is open!")
else:
    print("Port is closed or filtered!")
