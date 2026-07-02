from scapy.all import sniff

def packet_callback(packet):
    print(packet.summary())

print("Starting Packet Sniffer... Press CTRL+C to stop")

sniff(prn=packet_callback, count=10)
