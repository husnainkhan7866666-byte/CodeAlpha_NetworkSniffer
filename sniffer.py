CODE:
from scapy.all import sniff, IP, TCP, UDP, Raw

def process_packet(packet):
    print("\n" + "="*50)

    # Check IP layer
    if packet.haslayer(IP):
        ip = packet[IP]

        print(f"[+] New Packet Captured")
        print(f"Source IP      : {ip.src}")
        print(f"Destination IP : {ip.dst}")

        # Protocol detection
        if packet.haslayer(TCP):
            tcp = packet[TCP]
            print("[*] Protocol     : TCP")
            print(f"Source Port    : {tcp.sport}")
            print(f"Destination Port: {tcp.dport}")

        elif packet.haslayer(UDP):
            udp = packet[UDP]
            print("[*] Protocol     : UDP")
            print(f"Source Port    : {udp.sport}")
            print(f"Destination Port: {udp.dport}")

        # Payload check
        if packet.haslayer(Raw):
            payload = packet[Raw].load
            print(f"[DATA] Payload   : {payload[:50]}")  # limit output

def start_sniffer():
    print("Starting Network Sniffer...")
    sniff(prn=process_packet, store=False)

if __name__ == "__main__":

Scapy sniffing logic
sniff(prn=analyze_packet, store=False)
just need some outputs???
sniff(prn=analyze_packet, count=10 , store=False)
    (These payloads captures live packets and send every packet to the funtions)

Packet analysis function
def analyze_packet(packet):
   (This payload extracts ip, detects protocol(TCP,UDP), Show ports and reads payloads)

HOW TO RUN
sudo python3 sniffer.py

Stop:
CTRL + C
