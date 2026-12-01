import ipaddress

def check_ip(target):
    try:
        ipaddress.IPv4Address(target)
        return True
    
    except ipaddress.AddressValueError:
        return False