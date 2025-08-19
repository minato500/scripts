from scapy.all import IP, TCP, sr1
import argparse
import pyfiglet

# Banner
ascii_banner = pyfiglet.figlet_format("PORT SCANNER")
print(ascii_banner)

# Argument parser
parser = argparse.ArgumentParser(description="Simple Stealth SYN Port Scanner")
parser.add_argument("-ip", "--ipaddress", required=True, help="Target IP address")
parser.add_argument("-p", "--ports", default="", help="Port range, use -p- for all ports")
args = parser.parse_args()

target = args.ipaddress

# Decide port range
if args.ports == "-":
    port_range = range(1, 65536)  # Full range
else:
    port_range = range(1, 1025)   # Default well-known ports

print(f"Scanning target: {target}")
print(f"Port range: {port_range.start}-{port_range.stop - 1}\n")

open_ports = []

# Stealth scan
for port in port_range:
    pkt = IP(dst=target)/TCP(dport=port, flags="S")  # SYN packet
    resp = sr1(pkt, timeout=1, verbose=0)

    if resp and resp.haslayer(TCP):
        if resp.getlayer(TCP).flags == 0x12:  # SYN-ACK
            print(f"[+] Port {port} is open")
            open_ports.append(port)
            # Send RST to close
            rst_pkt = IP(dst=target)/TCP(dport=port, flags="R")
            sr1(rst_pkt, timeout=1, verbose=0)

# Final result
if open_ports:
    print("\nOpen ports:", ", ".join(map(str, open_ports)))
else:
    print("\nNo ports are open")

