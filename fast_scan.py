import socket
import threading

# Get target IP from user
target = input("Enter target IP: ")

# Scan function
def scan(port):
    print(f"Scanning Port {port}")

    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(0.3)

    result = s.connect_ex((target, port))

    if result == 0:
        print(f"[+] Port {port} OPEN")

    s.close()


# Scan common ports
for port in range(1, 1025):
    t = threading.Thread(target=scan, args=(port,))
    t.start()
