
# Cybersecurity Projects

[← Back to Profile](../README.md)

A collection of security labs and projects where I experiment with detection, monitoring and network security.

---

## 01. Wazuh Detection Engineering

**Custom detection for suspicious encoded PowerShell activity**

Built and tested a custom Wazuh rule to detect suspicious encoded PowerShell execution using Windows and Sysmon telemetry.

**What I worked on**
- Configured Windows endpoint monitoring with Sysmon and Wazuh.
- Created a custom detection rule.
- Executed a test command and investigated the generated event.
- Confirmed a Level 12 Wazuh alert.
- Mapped the activity to MITRE ATT&CK T1059.001.

**Tools:** Wazuh · Sysmon · Windows · PowerShell

![Wazuh alert](../assets/wazuh-alert.png)

<details>
<summary>View technical evidence</summary>

**Local detection rules**

![Local rules](../assets/wazuh-local-rules.png)

**PowerShell test**

![PowerShell test](../assets/wazuh-powershell-test.png)

**Event investigation**

![Discover events](../assets/wazuh-discover-events.png)

**Rule hits**

![Rule hits](../assets/wazuh-rule-hits.png)

**Rule details**

![Rule details](../assets/wazuh-rule-details.png)

</details>

---

## 02. Network Security Monitoring & Detection Lab

A practical lab connecting packet visibility, intrusion detection rules and network traffic analysis.

**What I worked on**
- Used Nmap to identify exposed services.
- Captured and inspected network traffic using Wireshark.
- Created Suricata rules for ICMP activity and TCP SYN scans.
- Analysed generated alerts.
- Used Python to summarise alert information.
- Documented basic host-hardening findings.

**Tools:** Nmap · Wireshark · Suricata · Python · tcpdump

![Network architecture](../assets/nsm-architecture.svg)

<details>
<summary>View network evidence</summary>

![SYN scan alert](../assets/syn-scan-alert.jpg)

![TCP analysis](../assets/wireshark-tcp.png)

![ARP analysis](../assets/wireshark-arp.png)

![DNS analysis](../assets/wireshark-dna.png)

</details>

---

## 03. Malware Detection Dashboard

Built a Wazuh dashboard to review Windows security alerts, suspicious PowerShell activity, MITRE ATT&CK tactics and alert volume over time.

**What I worked on**
- Created dashboard visualisations.
- Reviewed suspicious PowerShell and process activity.
- Grouped security events for easier investigation.
- Visualised MITRE ATT&CK tactic information.
- Analysed alert trends over time.

**Tools:** Wazuh · Sysmon · Windows

![Dashboard overview](../assets/malware-dashboard-overview.png)

<details>
<summary>View dashboard panels</summary>

![MITRE dashboard](../assets/malware-dashboard-mitre.png)

![PowerShell dashboard](../assets/malware-dashboard-powershell.png)

![Timeline](../assets/malware-dashboard-timeline.png)

</details>

---

[← Back to Profile](../README.md)
