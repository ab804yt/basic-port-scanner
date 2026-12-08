
import socket

def scan_port(target, port):
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(1)
        result = sock.connect_ex((target, port))
        sock.close()

        if result == 0:
            print(f"[+] Port {port}: OPEN")
        else:
            print(f"[-] Port {port}: CLOSED")

    except socket.gaierror:
        print("Invalid hostname.")
        return False

    return True


target = input("Enter your own device's IP address: ")

print(f"\nScanning {target}...\n")

for port in [21, 22, 80, 443, 8080]:
    if not scan_port(target, port):
        break

print("\nScan completed!")
input("\nPress Enter to exit...")
