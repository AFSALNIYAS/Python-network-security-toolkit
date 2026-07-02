from scapy.all import ARP, Ether, srp

target = input("enter target:")

arp = ARP(pdst=target)
ether = Ether(dst="ff:ff:ff:ff:ff:ff")

packet = ether / arp

result = srp(packet, timeout=3, verbose=0)[0]

print("Live Devices:")

for sent, received in result:
    print(received.psrc, "-", received.hwsrc)
