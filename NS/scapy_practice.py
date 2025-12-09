from scapy.all import *

# Example: Create a custom packet
custom_packet = Ether() / IP(dst="172.24.69.34") / TCP() / "Hello, Kaaalu!" # type: ignore

# Print the packet details
print("Crafted Packet:")
custom_packet.show()

sendp(custom_packet, iface="Intel(R) Wireless-AC 9560")
# rdpcap
# wrpcap