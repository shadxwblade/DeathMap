#import socket
#import ipaddress
#import argparse
#import scapy
from scanner.resolver import resolve_target

def get_target():
    while True:
        target = input("Enter target: ").strip()

        resolved_ip = resolve_target(target)

        if resolved_ip is not None:
            print(f"Target: {resolved_ip}\nScan started!")
            return resolved_ip
        else:
            print("[ERROR] Unable to resolve target")
target = get_target()
