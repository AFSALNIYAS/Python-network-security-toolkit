from scapy.all import IP, TCP, sr1

target = "127.0.0.1"     # test localhost first
ports = [21, 22, 53, 80, 443]

print("Starting SYN Scan...")

for port in ports:
    pkt = IP(dst=target) / TCP(dport=port, flags="S")

    resp = sr1(pkt, timeout=2, verbose=0)

    if resp is None:
        print(f"[?] Port {port} FILTERED / No Response")

    elif resp.haslayer(TCP):
        if resp[TCP].flags == 18:
            print(f"[+] Port {port} OPEN")

        else:
            print(f"[-] Port {port} CLOSED")
