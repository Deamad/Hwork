from scapy.all import *

pkts = sniff(
    iface='Realtek 8852CE WiFi 6E PCI-E NIC', 
    filter='tcp[13] == 2', 
    prn=lambda x: x.summary(),
    count=5
)
