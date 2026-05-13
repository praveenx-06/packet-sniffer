import sys
import os
import time
from datetime import datetime
from colorama import Fore, Style, init

# Standard Scapy imports
from scapy.all import sniff, IP, TCP, UDP, ICMP, wrpcap, conf

# --- WINDOWS FIX ---
# This line tells Scapy to use Npcap/WinPcap directly, 
# which avoids the 'nofilter' argument bug on Windows systems.
conf.use_pcap = True 

# Initialize Colorama for professional UI
init(autoreset=True)

class PacketWatcher:
    def __init__(self):
        self.interface = None
        self.packet_list = []
        self.log_file = "logs/traffic_log.txt"
        self.stats = {"Total": 0, "TCP": 0, "UDP": 0, "ICMP": 0}
        
        # Filtering State
        self.filter_ip = None
        self.filter_proto = None

        # Create required directories
        os.makedirs("logs", exist_ok=True)
        os.makedirs("captures", exist_ok=True)

    def clear_screen(self):
        os.system('cls' if os.name == 'nt' else 'clear')

    def print_banner(self):
        print(f"{Fore.CYAN}{'='*65}")
        print(f"{Fore.CYAN}      🛡️  ENTERPRISE NETWORK ANALYZER - PRO VERSION")
        print(f"{Fore.CYAN}{'='*65}{Style.RESET_ALL}")

    def packet_handler(self, packet):
        """Highly efficient packet processing callback"""
        if not packet.haslayer(IP):
            return

        # Filtering Logic (Efficient early-exit)
        if self.filter_ip and (packet[IP].src != self.filter_ip and packet[IP].dst != self.filter_ip):
            return
        if self.filter_proto and packet[IP].proto != self.filter_proto:
            return

        # Statistical Analysis
        self.stats["Total"] += 1
        proto_name = "OTHER"
        if packet.haslayer(TCP): 
            self.stats["TCP"] += 1
            proto_name = "TCP"
        elif packet.haslayer(UDP): 
            self.stats["UDP"] += 1
            proto_name = "UDP"
        elif packet.haslayer(ICMP): 
            self.stats["ICMP"] += 1
            proto_name = "ICMP"

        # Console Output
        timestamp = datetime.now().strftime("%H:%M:%S")
        src, dst = packet[IP].src, packet[IP].dst
        print(f"[{Fore.GREEN}{timestamp}{Style.RESET_ALL}] "
              f"{Fore.YELLOW}{proto_name:5}{Style.RESET_ALL} | "
              f"{Fore.WHITE}{src:15} -> {dst:15}{Style.RESET_ALL} | Size: {len(packet)}")

        # Background Logging
        with open(self.log_file, "a") as f:
            f.write(f"[{timestamp}] {proto_name} {src}->{dst}\n")
        
        # Buffer for PCAP export
        self.packet_list.append(packet)

    def select_interface(self):
        """Windows-specific interface selection logic"""
        self.clear_screen()
        self.print_banner()
        print(f"{Fore.YELLOW}Scanning for Active Network Adapters...\n")
        print(conf.ifaces)
        print(f"\n{Fore.CYAN}{'-'*65}")
        
        try:
            choice = int(input(f"{Fore.WHITE}Enter Interface INDEX Number: "))
            self.interface = conf.ifaces.dev_from_index(choice)
            print(f"{Fore.GREEN}[+] Target set to: {self.interface.description}")
            time.sleep(1.5)
        except Exception:
            print(f"{Fore.RED}[!] Selection Error. Please enter a valid number.")
            time.sleep(2)
            self.select_interface()

    def start_sniffing(self):
        if not self.interface:
            self.select_interface()
        
        self.clear_screen()
        self.print_banner()
        print(f"{Fore.GREEN}[*] Monitoring: {self.interface.description}")
        print(f"{Fore.RED}[*] Press Ctrl+C to stop...")

        try:
            # We use 'iface' as the actual interface object we got from 'dev_from_index'
            # We set 'filter' to empty to catch everything initially for testing
            sniff(iface=self.interface, prn=self.packet_handler, store=0)
        except KeyboardInterrupt:
            self.finish()
        except Exception as e:
            print(f"{Fore.RED}[!] Error: {e}")
            input("\nPress Enter...")

    def finish(self):
        """Saves data and displays session report"""
        print(f"\n\n{Fore.YELLOW}[*] Finalizing Forensic PCAP...")
        pcap_name = f"captures/session_{int(time.time())}.pcap"
        if self.packet_list:
            wrpcap(pcap_name, self.packet_list)
            print(f"{Fore.CYAN}[+] Saved to: {pcap_name}")
        
        print(f"\n{Fore.CYAN}--- Session Statistics ---")
        for k, v in self.stats.items(): print(f"{k}: {v}")
        
        # Reset data for next run
        self.packet_list = []
        for k in self.stats: self.stats[k] = 0
        input(f"\n{Fore.WHITE}Press Enter to return to Dashboard...")

    def menu(self):
        while True:
            self.clear_screen()
            self.print_banner()
            print("1. Start Capture")
            print("2. Set IP Filter")
            print("3. Switch Interface")
            print("4. Exit")
            
            cmd = input(f"\n{Fore.CYAN}Selection > ")
            if cmd == '1': self.start_sniffing()
            elif cmd == '2': self.filter_ip = input("Enter Target IP: ") or None
            elif cmd == '3': self.select_interface()
            elif cmd == '4': sys.exit()

if __name__ == "__main__":
    # Windows Check
    if os.name == 'nt':
        print(f"{Fore.YELLOW}[!] Ensuring Windows compatibility...")
    
    app = PacketWatcher()
    app.menu()