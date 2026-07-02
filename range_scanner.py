import socket

# Get network prefix from user
network = input("Enter network prefix (example 192.168.1): ")

# Scan host range
for host in range(1, 255):
    ip = f"{network}.{host}"
    print(f"\nScanning {ip}")

    # Common ports
    for port in [21, 22, 53, 80, 443, 8080]:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(0.5)

        result = s.connect_ex((ip, port))

        if result == 0:
            print(f"[+] {ip} → Port {port} OPEN")

        s.close()
