# 🔍 Network Port Scanner & Service Auditor

### Trainlyze Cyber Security Internship – Task 1

A Python-based Network Port Scanner that identifies open and closed TCP ports, detects associated services, and generates scan reports.

## 📌 Project Overview

This project is developed as part of the Trainlyze Cyber Security Internship – Task 1.

The Network Port Scanner is a Python-based tool designed to scan a specified IP address or domain within a custom port range. It identifies open and closed TCP ports, detects common services, and saves the scan results in a text file.

## 🎯 Objectives

- Identify open and closed TCP ports.
- Validate IP addresses and domain names.
- Identify common network services.
- Understand TCP connect scanning.
- Generate scan reports automatically.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Socket | TCP port scanning |
| IP Address | Target validation |
| ThreadPoolExecutor | Multithreaded scanning |
| Datetime | Scan date and time |
| File Handling | Saving scan reports |

## ✨ Features

- IP address and domain validation.
- Custom port range selection.
- TCP connect scanning.
- Open and closed port detection.
- Basic service identification.
- Multithreaded scanning.
- Automatic scan report generation.
- Scan date and target information.

## ⚙️ How to Run

**1. Install Python**

Download and install Python on your system.

**2. Clone the repository**

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

**3. Open the project folder**

```bash
cd Trainlyze_Security_T1
```

**4. Run the program**

```bash
py port_scanner.py
```

**5. Enter the target details**

Example:

```text
Target IP: 127.0.0.1
Starting Port: 8000
Ending Port: 8001
```

## 💻 Sample Scan Output

```text
=== NEW SCAN ===

Scan Date: 2026-12-15 16:41:08
Target: 127.0.0.1
Port Range: 8000-8001

Port: 8000
Status: OPEN
Service: HTTP-ALT

Port: 8001
Status: CLOSED
Service: Unknown
```

## 📊 Scan Results

| Port | Status | Service |
|---|---|---|
| 8000 | 🟢OPEN | HTTP-ALT |
| 8001 | 🔴CLOSED | Unknown |

### Findings

- Port 8000 was found OPEN because a local HTTP server was running.
- Port 8001 was found CLOSED because no service was listening on that port.

## 📁 Project Structure

```text
Network-Port-Scanner/
│
├── port_scanner.py
├── README.md
├── scan_report.txt
├── Security_audit_report.md
│
└── screenshots/
    ├── terminal_output.png
    └── scan_report.png
```

## 📚 Learning Outcomes

- Understanding IP addresses and port numbers.
- Learning TCP/IP networking fundamentals.
- Using Python Socket Programming.
- Understanding network reconnaissance.
- Identifying open and closed ports.
- Generating automated scan reports.


## 🔐 Security Note

This tool is developed for educational and cybersecurity learning purposes.

Only scan systems that you own or have explicit permission to test.



## 👨‍💻 Author

**Krushna Potdar**

TY BCA Student | Aspiring Cybersecurity Professional

**Internship:** Trainlyze Cyber Security Internship – Task 1
