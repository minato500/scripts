import socket
import pyfiglet
import argparse

ascii_banner = pyfiglet.figlet_format("PORT SCANNER")
print(ascii_banner)
parser = argparse.ArgumentParser(description="Simple Port Scanner")
parser.add_argument("-ip", "--ipaddress", required=True, help="Target IP address")
args = parser.parse_args()
target = args.ipaddress
print()
num = 65535

for port in range(num):
    s = socket.socket()
    s.settimeout(1)
    try:
        s.connect((target,port))
        print(f"[+] Port {port} is open")
        s.close()
    except:
        pass
