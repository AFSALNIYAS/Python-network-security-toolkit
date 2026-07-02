import os

while True:
    print("\n=== Advanced Network Security Toolkit ===")
    print("1. Basic Port Scanner")
    print("2. Smart Scanner")
    print("3. Fast Scanner")
    print("4. ARP Scanner")
    print("5. Packet Sniffer")
    print("6. SYN Scanner")
    print("7. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        os.system("python3 scanner.py")

    elif choice == "2":
        os.system("python3 smart_scanner.py")

    elif choice == "3":
        os.system("python3 fast_scan.py")

    elif choice == "4":
        os.system("sudo python3 arp_scan.py")

    elif choice == "5":
        os.system("sudo python3 sniffer.py")

    elif choice == "6":
        os.system("sudo python3 syn_scan.py")

    elif choice == "7":
        print("Exiting Toolkit...")
        break

    else:
        print("Invalid choice")
