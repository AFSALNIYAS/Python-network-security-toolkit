import socket

services = {
    53: "DNS",
    80: "HTTP",
    443: "HTTPS"
}

ports = [53,80,443]

for host in range(70,80):
    ip = f"10.13.121.{host}"
    print(f"\nScanning {ip}")

    for port in ports:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(0.5)

        result = s.connect_ex((ip, port))

        if result == 0:
            print(f"[+] {ip} -> {port} ({services[port]}) OPEN")

        s.close()
