
# Hey, I'm Sam Daniel John 👋

[![LinkedIn](https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/sam-daniel-john/)
[![Email](https://img.shields.io/badge/Email-EA4335?style=for-the-badge&logo=gmail&logoColor=white)](mailto:sam.daniel.john@outlook.com)

I'm a cybersecurity student, blue team enthusiast, and hands-on security builder. I write about what I'm working on, what I'm experimenting with, and what I learn along the way. That could be detection engineering, threat hunting, network security, digital forensics, usable security, or whatever else catches my curiosity.

---

## Skills

| Area | Skills |
|---|---|
| Security Monitoring | Wazuh, Sysmon, alert investigation |
| Detection Engineering | Custom Wazuh rules, PowerShell detection |
| Network Security | Wireshark, Suricata, Nmap, packet analysis |
| Digital Forensics | Disk image analysis, filesystem investigation |
| Web Security | Burp Suite, web application security testing |
| User Research | Interviews, empathy mapping, affinity diagramming |
| Scripting | Python, log analysis and automation |
| Systems | Linux, Windows, Docker |

## Tools

**Monitoring & Detection**

![Wazuh](https://img.shields.io/badge/Wazuh-4A90E2?style=flat-square&logo=wazuh&logoColor=white)
![Splunk](https://img.shields.io/badge/Splunk-000000?style=flat-square&logo=splunk&logoColor=white)
![Sysmon](https://img.shields.io/badge/Sysmon-0078D4?style=flat-square&logo=windows&logoColor=white)

**Network & Web Security**

![Wireshark](https://img.shields.io/badge/Wireshark-1679A7?style=flat-square&logo=wireshark&logoColor=white)
![Suricata](https://img.shields.io/badge/Suricata-EF3B2D?style=flat-square&logoColor=white)
![Nmap](https://img.shields.io/badge/Nmap-004370?style=flat-square&logoColor=white)
![Burp Suite](https://img.shields.io/badge/Burp_Suite-FF6633?style=flat-square&logo=burpsuite&logoColor=white)

**Systems & Development**

![Linux](https://img.shields.io/badge/Linux-FCC624?style=flat-square&logo=linux&logoColor=black)
![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white)
![Git](https://img.shields.io/badge/Git-F05032?style=flat-square&logo=git&logoColor=white)

---

## Cybersecurity Projects

<a href="#cybersecurity-projects">
  <img src="assets/soc-click-me.gif" alt="SOC analyst working at a computer. Click to explore my projects." width="320">
</a>

### 01. Wazuh Detection Engineering

**Custom detection for suspicious PowerShell activity**

Built and tested a custom Wazuh rule to detect suspicious encoded PowerShell execution using Windows and Sysmon telemetry.

- Configured a Windows endpoint with Sysmon and Wazuh.
- Created a custom rule for suspicious encoded PowerShell commands.
- Executed a harmless test command and investigated the resulting alert.
- Confirmed a Level 12 Wazuh alert.
- Mapped the activity to MITRE ATT&CK T1059.001.

**Tools:** Wazuh · Sysmon · Windows · PowerShell

![Wazuh alert](assets/wazuh-alert.png)

<details>
<summary>View more project evidence</summary>

![Wazuh local rules](assets/wazuh-local-rules.png)

![PowerShell test](assets/wazuh-powershell-test.png)

![Wazuh events](assets/wazuh-discover-events.png)

![Wazuh rule hits](assets/wazuh-rule-hits.png)

![Wazuh rule details](assets/wazuh-rule-details.png)

</details>

---

### 02. Network Security Monitoring & Detection Lab

Built a controlled network-monitoring lab connecting packet visibility, intrusion detection rules, and basic alert analysis.

- Captured and inspected ARP, DNS, TCP and ICMP traffic.
- Used Nmap to identify exposed services on the lab gateway.
- Created Suricata rules for ICMP activity and TCP SYN scans.
- Analysed generated alerts using fast.log.
- Used Python to summarise alert counts, sources and destinations.
- Documented initial SSH and firewall hardening recommendations.

**Tools:** Kali Linux · Nmap · Wireshark · Suricata · Python · tcpdump

![Network monitoring architecture](assets/nsm-architecture.svg)

<details>
<summary>View network evidence</summary>

![TCP SYN scan alert](assets/syn-scan-alert.jpg)

![TCP packet analysis](assets/wireshark-tcp.png)

![ARP packet analysis](assets/wireshark-arp.png)

![DNS packet analysis](assets/wireshark-dna.png)

</details>

---

### 03. Malware Detection Dashboard

Built a Wazuh dashboard to review Windows security alerts, suspicious PowerShell activity, MITRE ATT&CK tactics and alert volume over time.

- Created alert severity visualisations.
- Reviewed PowerShell and cmd.exe process activity.
- Grouped suspicious-event descriptions.
- Visualised MITRE ATT&CK tactic labels.
- Plotted alert counts over time.

The dashboard is an initial triage aid, not a standalone malware verdict.

**Tools:** Wazuh · Windows telemetry · Sysmon · Dashboard visualisations

![Malware dashboard](assets/malware-dashboard-overview.png)

<details>
<summary>Explore dashboard panels</summary>

![MITRE ATT&CK dashboard](assets/malware-dashboard-mitre.png)

![PowerShell dashboard](assets/malware-dashboard-powershell.png)

![Timeline](assets/malware-dashboard-timeline.png)

![PowerShell terminal](assets/malware-dashboard-powershell-terminal.png)

</details>

---

## Research & Usable Security

### 04. Behind the Digital Trail

**Usable Privacy Research**

Explored how people understand privacy and data sharing when casting content from a phone to a TV.

Research focus:
- User expectations about how casting works.
- What people believe is shared between connected devices.
- Gaps between system behaviour and user understanding.
- How clearer feedback and explanations could support informed decisions.

---

### 05. User-Centered Research: German Learning Barriers

A research project investigating the behavioural, motivational and practical barriers students face when learning German alongside university life.

Methods and activities:
- Qualitative interviews.
- Participant profile and response synthesis.
- Empathy mapping.
- Affinity diagramming.
- Translating research insights into design opportunities.

One design direction explored was turning moments of digital distraction into short vocabulary-learning opportunities.

![User research](assets/user-research.png)

<details>
<summary>Research artefacts</summary>

![Empathy map](assets/empathy-map.png)

![Affinity diagram](assets/affinity-diagram.png)

</details>

---

### 06. Do Users Understand Security Warnings?

A usable-security study exploring how people interpret permission prompts and security warnings when making security-related decisions.

**Research focus:**
- How users interpret security messages.
- How they understand permission prompts.
- What influences their decisions.
- How warnings can communicate risks more clearly.

![Security warning study](assets/security-warning-study.png)

<details>
<summary>Study material</summary>

![Security survey](assets/security-survey-1.png)

![Security survey](assets/security-survey-2.png)

</details>

---

### 07. The Owl App

**Human-Centred Design Project**

A student-centred sustainability platform concept developed around campus behaviour and participation.

- Mapped user needs and behaviours.
- Created personas and storyboards.
- Developed low- and high-fidelity designs.
- Iterated the concept using feedback.

**Methods:** User research · Personas · Storyboarding · Figma

![Owl App prototype](assets/owl-high-fidelity.png)

<details>
<summary>Explore design process</summary>

![Low fidelity design](assets/owl-low-fidelity.png)

![Owl App storyboard](assets/owl-storyboard.png)

</details>

---

## Security & Risk Case Studies

### 08. Cybersecurity & Data Governance Assessment

A case study connecting security findings with risk, control mapping, ownership and remediation planning.

**Focus:** NIS2 · GDPR · Risk assessment · Remediation planning

### 09. AI Privacy & Security Risk Assessment

A case study exploring data flows, privacy risks and practical safeguards in a fictional AI-assisted workflow.

**Focus:** AI security · Privacy by design · PII · Data-flow analysis

---

## A little more about me

- Cybersecurity Master's student at Saarland University.
- Interested in blue team operations, detection engineering and digital forensics.
- Enjoy learning by building, testing and documenting.
- Outside cybersecurity: anime, gaming and exploring new things.

---

## Connect

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-0A66C2?style=flat-square&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/sam-daniel-john/)
[![Email](https://img.shields.io/badge/Email-Contact-EA4335?style=flat-square&logo=gmail&logoColor=white)](mailto:sam.daniel.john@outlook.com)


