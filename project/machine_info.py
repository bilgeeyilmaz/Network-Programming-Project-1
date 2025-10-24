import socket
import netifaces

def get_machine_info():
    """
    This function prints basic network information about the local machine.
    It shows the hostname, IP address, and all active network interfaces.
    
    """
 
    host_name = socket.gethostname()
    try:
        ip_address = socket.gethostbyname(host_name)
    except socket.gaierror:
        ip_address = "Not Found!"

    print("Host name: %s" % host_name)
    print("IP address: %s" % ip_address)

    print("\nNetwork interfaces and IP addresses:")
    for interface in netifaces.interfaces():
        addrs = netifaces.ifaddresses(interface)
        ipv4s = addrs.get(netifaces.AF_INET, [])
        for ip in ipv4s:
            print("  - %s: %s" % (interface, ip['addr']))

if __name__ == "__main__":
    get_machine_info()
