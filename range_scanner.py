import socket

for host in range(70, 80):
    ip = f"10.13.121.{host}"
    print(f"\nScanning {ip}")

    for port in [53,80,443]:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(0.5)

        result = s.connect_ex((ip, port))

        if result == 0:
            print(f"[+] {ip} -> Port {port} OPEN")

        s.close()
