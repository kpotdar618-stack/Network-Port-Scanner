
import socket
import ipaddress
from datetime import datetime
from concurrent.futures import ThreadPoolExecutor

# Common service names
services = {
    21: "FTP",
    22: "SSH",
    25: "SMTP",
    53: "DNS",
    80: "HTTP",
    110: "POP3",
    143: "IMAP",
    443: "HTTPS",
    3306: "MySQL",
    8000: "HTTP-ALT",
    8080: "HTTP-Proxy"
}

# Get target from user
target = input("Enter authorized target IP or domain: ")

# Validate target
try:
    ip = socket.gethostbyname(target)
    ipaddress.IPv4Address(ip)
except (socket.gaierror, ipaddress.AddressValueError):
    print("Invalid IP address or domain.")
    raise SystemExit

# Get port range
try:
    start_port = int(input("Enter starting port: "))
    end_port = int(input("Enter ending port: "))

    if not (1 <= start_port <= end_port <= 65535):
        raise ValueError

except ValueError:
    print("Invalid port range.")
    raise SystemExit

# Store scan results
results = []

def scan_port(port):
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(1)

        result = s.connect_ex((ip, port))

        if result == 0:
            service = services.get(port, "Unknown")
            status = "OPEN"

            if service == "Unknown":
                try:
                    service = socket.getservbyport(port, "tcp")
                except OSError:
                    pass

            banner = "Not available"

            # Basic banner grabbing
            try:
                if port in (80, 8000, 8080):
                    s.sendall(
                        b"HEAD / HTTP/1.0\r\nHost: localhost\r\n\r\n"
                    )

                data = s.recv(1024)

                if data:
                    banner = data.decode(
                        "utf-8", errors="replace"
                    ).strip().replace("\r", " ").replace("\n", " ")[:150]

            except (socket.timeout, OSError):
                pass

        else:
            service = "Unknown"
            status = "CLOSED"
            banner = "Not available"

        # Add both OPEN and CLOSED ports
        results.append((port, status, service))

        s.close()

    except OSError:
        pass

print("\nStarting TCP Port Scan...")
print("Target:", ip)
print("Port Range:", start_port, "-", end_port)

# Multithreaded scanning
with ThreadPoolExecutor(max_workers=20) as executor:
    list(executor.map(scan_port, range(start_port, end_port + 1)))

# Display results
results.sort()

print("\n======= SCAN RESULTS ========")

for port, status, service  in results: 
        print("Port:", port)
        print("Status:", status)
        print("Service:", service)
        print("-------------------------")

# Save report
with open("scan_report.txt", "a", encoding="utf-8") as file:
    file.write("\n===NEW SCAN===\n")
    file.write("Scan Date: " + str(datetime.now()) + "\n")
    file.write("Target: " + ip + "\n")
    file.write(f"Port Range: {start_port}-{end_port}\n")

    for port, status, service, in results:
            file.write(f"Port: {port}\n")
            file.write(f"Status: {status}\n")
            file.write(f"Service: {service}\n")
           
   
print("\nReport saved successfully: scan_report.txt")
print("Scan completed.")
