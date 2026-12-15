# 🛡️ Enterprise Network Analyzer & Packet Sniffer (v1.0)

A modular, high-performance Python application designed for real-time network traffic analysis, packet decoding, and threat detection. Built using Scapy, this tool intercepts raw network packets, classifies protocols, logs activity for forensic analysis, and exports standard `.pcap` files compatible with Wireshark.

---
🛡️ Enterprise Network Analyzer & Packet Sniffer (v1.0)
A modular, high-performance Python application designed for real-time network traffic analysis, packet decoding, and threat detection. Built using Scapy, this tool intercepts raw network packets, classifies protocols, logs activity for forensic analysis, and exports standard `.pcap` files compatible with Wireshark.
---
🌟 Key Features
Real-Time Packet Capture: Decodes and streams live TCP, UDP, and ICMP traffic directly in the terminal with colored UI feedback.
Network Anomaly & Threat Detection: Automatically flags potential security risks such as Null Scans and probing of sensitive ports (e.g., SSH, FTP, RDP, SMB).
Protocol & Traffic Statistics: Calculates live session metrics including total packets captured and protocol breakdown ratios.
Forensic PCAP Export: Automatically compiles captured packets into `.pcap` format upon termination for deep-packet inspection in Wireshark.
Windows Npcap Integration: Configured to handle raw Windows sockets cleanly and resolve driver conflicts with dynamic interface binding.
---
🛠️ Tech Stack & Dependencies
Language: Python 3.10+
Packet Manipulation Engine: `scapy`
CLI Styling & UI: `colorama`
Packet Capture Driver: `Npcap` (Windows) / `libpcap` (Linux/macOS)
---
📋 Prerequisites & Installation
1. Install Npcap (Windows Users)
Because Windows blocks raw socket access by default, you must install Npcap:
Download Npcap from Npcap.com.
Crucial: During installation, check the box for "Install Npcap in WinPcap API-compatible Mode".
2. Environment Setup
Clone the repository and navigate into the project directory:
```cmd
git clone https://github.com/your-username/packet-sniffer.git
cd packet-sniffer
```
Create and activate a virtual environment:
```cmd
python -m venv venv
venv\\Scripts\\activate
```
Install the required Python packages:
```cmd
venv\\Scripts\\pip.exe install scapy colorama
```
---
🚀 Usage
> \*\*⚠️ Important:\*\* Packet sniffing requires direct hardware access. On Windows, you \*\*must open your terminal or VS Code as Administrator\*\* before running the script.
Launch the Sniffer:
```cmd
   venv\\Scripts\\python.exe sniffer.py
   ```
Select an Active Interface:
Select the Switch Interface option from the main menu to list all available network adapters.
Look for the adapter currently assigned a valid IPv4 address (e.g., your active Wi-Fi or Ethernet card).
Enter the corresponding Index Number.
Start Monitoring:
Select Start Live Capture to begin capturing live traffic.
Press `Ctrl + C` to stop the capture at any time and save session data.
---
📁 Project Structure
```text
packetr-sniffer/
│
├── sniffer.py            # Main application logic \& packet processor
├── requirements.txt      # Project dependencies
├── README.md             # Documentation
│
├── logs/                 # Stores plaintext activity logs
│   └── traffic\_log.txt
│
└── captures/             # Stores output PCAP files for Wireshark
    └── session\_xxxx.pcap
```
---
🔒 Security & Troubleshooting
Missing Module Errors (`colorama` / `scapy`): Ensure you are calling the Python executable inside your virtual environment using `venv\\Scripts\\python.exe sniffer.py`.
Zero Packets Captured: Check if you selected a disconnected adapter (with an APIPA address like `169.254.x.x`). Switch to an interface with an active network connection (e.g., `10.x.x.x` or `192.168.x.x`).
Permission Errors: Make sure your terminal reads `Administrator: Command Prompt` at the top.
---
📜 Disclaimer
This project is built strictly for educational, security research, and authorized network auditing purposes. Intercepting network traffic without explicit permission on networks you do not own or manage is illegal.
## 🌟 Key Features

* **Real-Time Packet Capture:** Decodes and streams live TCP, UDP, and ICMP traffic directly in the terminal with colored UI feedback.
* **Network Anomaly & Threat Detection:** Automatically flags potential security risks such as Null Scans and probing of sensitive ports (e.g., SSH, FTP, RDP).
* **Protocol & Traffic Statistics:** Calculates live session metrics including total packets captured and protocol breakdown ratios.
* **Forensic PCAP Export:** Automatically compiles captured packets into `.pcap` format upon termination for deep-packet inspection in Wireshark.
* **Windows Npcap Integration:** Configured to handle raw Windows sockets cleanly and resolve driver conflicts with dynamic interface binding.

---

## 🛠️ Tech Stack & Dependencies

* **Language:** Python 3.10+
* **Packet Manipulation Engine:** `scapy`
* **CLI Styling & UI:** `colorama`
* **Packet Capture Driver:** `Npcap` (Windows) / `libpcap` (Linux/macOS)

---

## 📋 Prerequisites & Installation

### 1. Install Npcap (Windows Users)
Because Windows blocks raw socket access by default, you **must** install Npcap:
1. Download Npcap from [Npcap.com](https://npcap.com/#download).
2. **Crucial:** During installation, check the box for **"Install Npcap in WinPcap API-compatible Mode"**.

### 2. Environment Setup

Clone the repository and navigate into the project directory:
```cmd
git clone [https://github.com/your-username/packet-sniffer.git](https://github.com/your-username/packet-sniffer.git)
cd packet-sniffer
