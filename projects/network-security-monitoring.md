
# 02. Network Security Monitoring & Detection Lab

**From packets to alerts: scanning, capturing and detecting traffic**

This lab followed the full chain of network detection: find what's exposed, watch the traffic, write rules to catch it, and make sense of the alerts afterwards.

## Lab Environment

I used two physical laptops on my own home network.

- **Kali Linux laptop:** Attacker machine used to generate network traffic.
- **Windows laptop:** Target machine running Suricata to inspect traffic coming from Kali.

I kept everything on my own devices and network, and didn't scan anything I don't own.

## Implementation

### 1. Network Reconnaissance

From the Kali laptop, I used **Nmap** to scan the target and see which ports and services were exposed, the same way an attacker would during reconnaissance.

This gave me a starting point for understanding what was visible on the target system.

### 2. Packet Capture and Analysis

While the scans ran, I captured traffic with **Wireshark** and **tcpdump** to see what a scan looks like at packet level.

Watching SYN packets hit port after port made the pattern much clearer than any textbook description.

I also inspected other network traffic, including TCP and ARP packets, to understand how devices communicate across the network.

### 3. Suricata Detection Rules

Next, I wrote custom **Suricata** rules to detect ICMP activity and TCP SYN scans.

I then ran pings and Nmap scans from the Kali laptop to generate test traffic and trigger the rules.

I checked the alerts Suricata produced to confirm that the rules were working as expected.

### 4. Alert Analysis

I also wrote a small **Python** script to summarise alert data so I could spot patterns without scrolling through raw logs.

Alongside the detection work, I documented basic host-hardening findings based on what the scans revealed, such as services that didn't need to be exposed.

## Screenshots & Evidence

### 1. SYN Scan Activity

![SYN scan alert](../assets/network-monitoring/syn-scan-alert.jpg)

*Network scanning activity generated during testing.*

### 2. Suricata SYN Detection

![Suricata SYN alert](../assets/network-monitoring/suricata-syn-alert.jpg)

*Suricata alert generated during the SYN scan test.*

### 3. TCP Packet Analysis

![Wireshark TCP capture](../assets/network-monitoring/wireshark-tcp.png)

*Inspecting TCP traffic in Wireshark.*

### 4. ARP Packet Analysis

![Wireshark ARP capture](../assets/network-monitoring/wireshark-arp.png)

*Inspecting ARP traffic between network devices.*

### 5. Additional Packet Investigation

![Wireshark additional capture](../assets/network-monitoring/wireshark-dna.png)

*Additional packet-level investigation.*

## Tools & Technologies

Kali Linux · Nmap · Wireshark · tcpdump · Suricata · Python · Windows

## What I Learned

The main takeaway was how closely attack and detection are linked.

Once you understand what a scan does on the wire, writing the rule to catch it gets much easier.

This lab helped me connect network reconnaissance, packet analysis and intrusion detection in one workflow, rather than treating them as separate topics.

---

[← Back to Cybersecurity Projects](README.md)

