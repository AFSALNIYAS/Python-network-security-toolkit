import socket

# Common services mapping
services = {
    21: "FTP",
    22: "SSH",
    53: "DNS",
    80: "HTTP",
    443: "HTTPS",
    8080: "HTTP-ALT"
}

ports = [21, 22, 53, 80, 443, 8080]

# Get network from user
network = input("Enter network prefix (example 192.168.1): ")

# Scan host range
for host in range(1, 255):
    ip = f"{network}.{host}"
    print(f"\nScanning {ip}")

    for port in ports:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(0.5)

        result = s.connect_ex((ip, port))

        if result == 0:
            print(f"[+] {ip} → Port {port} ({services[port]}) OPEN")

        s.close()
