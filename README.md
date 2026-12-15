# 🛡️ Enterprise Network Analyzer & Packet Sniffer (v1.0)

A modular, high-performance Python application designed for real-time network traffic analysis, packet decoding, and threat detection. Built using Scapy, this tool intercepts raw network packets, classifies protocols, logs activity for forensic analysis, and exports standard `.pcap` files compatible with Wireshark.

---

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
