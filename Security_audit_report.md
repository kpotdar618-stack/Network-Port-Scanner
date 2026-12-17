
Security Audit Report

Project: Network Port Scanner & Service Auditor

1. Objective
The objective of this project is to scan TCP ports and identify open and closed ports on an authorized target system.

2. Scan Details

- Target IP: 127.0.0.1
- Scan Type: TCP Connect Scan
- Port Range: 8000–8001
- Scan Date: 15 December 2026

3. Scan Results
Port| Status| Service
8000| OPEN| HTTP-ALT
8001| CLOSED| Unknown

4. Findings
- Port 8000 was found OPEN because a local HTTP server was running.
- The service identified on port 8000 was HTTP-ALT.
- Port 8001 was found CLOSED because no service was listening on that port.

5. Security Recommendations
- Close unnecessary open ports.
- Configure firewall rules properly.
- Disable unused network services.
- Keep software and services updated.
- Perform regular security checks.

6. Conclusion
The Network Port Scanner successfully scanned the localhost system and identified one open port and one closed port. This project helped demonstrate TCP port scanning and basic service identification using Python.