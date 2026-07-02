import socket
from save_results import save_txt
from save_json import save_json

services = {
    21: "FTP",
    22: "SSH",
    23: "TELNET",
    25: "SMTP",
    53: "DNS",
    80: "HTTP",
    443: "HTTPS",
    3306: "MySQL",
    8000: "HTTP-TEST"
}

print("=== Network Scanner by AfsalNiyas ===")

target = input("Enter IP address: ")

results = []

for port in services:
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(0.5)

    result = s.connect_ex((target, port))

    if result == 0:
        result_text = f"[+] Port {port} OPEN -> {services[port]}"
        print(result_text)

        save_txt("results.txt", result_text)

        results.append({
            "port": port,
            "service": services[port],
            "status": "OPEN"
        })

    else:
        result_text = f"[-] Port {port} CLOSED"
        save_txt("results.txt", result_text)

    s.close()

save_json("results.json", results)

print("\nScan Completed.")
print("Results saved in results.txt")
print("Results saved in results.json")
