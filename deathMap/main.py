#import socket
#import ipaddress
#import argparse
#import scapy
from scanner.validator import check_ip
from scanner.resolver import resolve_target

def get_target():
    while True:
        target = input("Enter target: ")
        if check_ip(target):
            print(f"Target: {target}")
            return target
        else:
            print("Invalid IP")
target = get_target()