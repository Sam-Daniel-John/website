
# 01. Wazuh Detection Engineering

**Custom detection for suspicious encoded PowerShell activity**

I wanted to see if I could detect encoded PowerShell myself instead of relying on Wazuh's default rules. Attackers often Base64-encode PowerShell commands to hide what they do, so this was a good first detection to build and test properly.

## Lab Environment

I built the lab using Oracle VirtualBox with separate Ubuntu, Windows and Kali Linux virtual machines.

| Virtual Machine | Purpose |
|---|---|
| Ubuntu | Hosted the Wazuh Manager and Dashboard |
| Windows | Monitored endpoint running Sysmon and the Wazuh agent |
| Kali Linux | Used to access the dashboard and generate test activity |

## Implementation

I started by installing Sysmon on the Windows VM with a configuration that captures process creation and full command lines, since a default Windows installation doesn't provide enough detail for this type of investigation.

Then I connected the Wazuh agent to the manager and checked that Sysmon events were reaching the dashboard.

Once the logs were flowing, I wrote a custom rule that looks for PowerShell launched with encoded-command arguments.

To test it, I generated encoded PowerShell activity on the Windows VM and inspected the event it created. I read through the raw log fields, identified the relevant fields to match on, and adjusted the rule until it triggered.

## Troubleshooting the Detection

My first version of the custom rule failed to trigger.

Instead of assuming the rule was correct, I inspected the incoming Sysmon events and checked the actual fields containing the process and command-line information.

I then adjusted the rule to match the event data and tested it again.

The updated rule successfully generated a **Level 12 alert**, which I mapped to **MITRE ATT&CK T1059.001 – PowerShell**.

The big lesson was that a detection rule isn't finished until you've actually triggered it. Working through the failed first version taught me more about how Wazuh decoders, event fields and rules work than simply reading the documentation.

## Detection Result

- **Detection:** Encoded PowerShell execution
- **Alert level:** 12
- **MITRE ATT&CK technique:** T1059.001 – PowerShell
- **Validation:** Successfully triggered using test activity

## Screenshots & Evidence

### 1. Custom Wazuh Rule

![Wazuh local rules](../assets/wazuh/wazuh-local-rules.png)

*Custom detection rule configured in Wazuh.*

### 2. Encoded PowerShell Test

![PowerShell test activity](../assets/wazuh/wazuh-powershell-test.png)

*PowerShell test activity used to validate the detection.*

### 3. Generated Wazuh Alert

![Wazuh alert](../assets/wazuh/wazuh-alert.png)

*Alert generated after the custom rule was corrected.*

### 4. Event Investigation

![Wazuh discover events](../assets/wazuh/wazuh-discover-events.png)

*Inspecting the incoming security events.*

### 5. Rule Details

![Wazuh rule details](../assets/wazuh/wazuh-rule-details.png)

*Reviewing the rule and its detection details.*

### 6. Rule Hits

![Wazuh rule hits](../assets/wazuh/wazuh-rule-hits.png)

*Events matching the custom detection.*

## Tools & Technologies

Wazuh · Sysmon · Windows · PowerShell · Kali Linux · Ubuntu · Oracle VirtualBox

## What I Learned

This project gave me practical experience with endpoint telemetry, custom detection rules and troubleshooting.

More importantly, it showed me why testing a detection against actual event data is essential. Writing a rule is only the starting point; understanding the logs, validating the conditions and confirming that the alert fires are what make the detection useful.

---

[← Back to Cybersecurity Projects](README.md)

