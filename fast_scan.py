import socket
import threading

target = "10.13.121.77"

def scan(port):
    print("Checking", port)

    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(0.3)

    if s.connect_ex((target, port)) == 0:
        print(f"[+] Port {port} OPEN")

    s.close()

for port in range(1, 200):
    t = threading.Thread(target=scan, args=(port,))
    t.start()
