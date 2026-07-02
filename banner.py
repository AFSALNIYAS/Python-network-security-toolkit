import socket

ip = input("Enter IP: ")
port = int(input("Enter Port: "))

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.settimeout(3)

try:
    s.connect((ip, port))

    # request send pannrom
    s.send(b"GET / HTTP/1.1\r\nHost: test\r\n\r\n")

    try:
        banner = s.recv(1024)
        print("Banner:", banner.decode(errors="ignore"))
    except:
        print("Connected but no banner")

except:
    print("Port closed / Connection refused")

s.close()
