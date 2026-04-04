# Active Information Gathering

**Tags:** #eJPT #ActiveRecon #PentestMethodology #Nmap #NetworkMapping
**Date:** 2026-04-01

---

## Overview

**Active information gathering** involves directly interacting with target systems and networks to collect data and identify potential vulnerabilities. This is in contrast to passive reconnaissance, which collects information without any direct interaction.

---

## Penetration Testing Methodology — Big Picture

Active information gathering sits within the broader pentest lifecycle:

```
1. Information Gathering (Passive + Active)
        ↓
2. Enumeration
        ↓
3. Vulnerability Analysis & Threat Modeling
        ↓
4. Exploitation
        ↓
5. Post-Exploitation
   - Local enumeration
   - Privilege escalation
   - Credential/hash harvesting
   - Persistence
   - Detection evasion
   - Lateral movement / pivoting
        ↓
6. Reporting & Cleanup
```

> The process is **cyclical** — after lateral movement to a new system, you repeat post-exploitation phases on that system.

---

## Passive vs. Active Information Gathering

| | Passive | Active |
|--|---------|--------|
| **Interaction with target** | None — uses public sources only | Direct interaction (scanning, probing) |
| **Techniques** | WHOIS, DNS lookups, Google Dorks, social media, Shodan | Port scanning, host discovery, service/OS fingerprinting |
| **Risk of detection** | Low | Higher — traffic reaches the target |
| **Stage in course** | Previous course | This course |

---

## What Passive Info Gathering Covered (Previous Course)

- WHOIS lookups — identifying domain/IP block owners
- Passive DNS reconnaissance
- Social media profiling
- Google Dorks / search engine dorking
- Tools: Netcraft, Sublist3r, theHarvester, wafw00f

---

## Active Information Gathering — This Course

Focused on **network-level scanning** using **NMAP**:

### 1. Network Mapping
- Understanding the **topology** of a target network
- Identifying active hosts, potential subnets, and network structure

### 2. Host Discovery
- Determining which IP addresses have **live systems** on the network
- Tools: NMAP (`-sn` ping scan, ICMP echo, ARP)

### 3. Port Scanning
- Identifying **open TCP/UDP ports** on each active host
- Tools: NMAP (SYN scan, connect scan, UDP scan)

### 4. Service Detection
- Identifying **what service is running** on each open port
- Tools: NMAP (`-sV` version detection)

### 5. Operating System Fingerprinting
- Determining the **OS** running on each active host
- Tools: NMAP (`-O` OS detection)

---

## Primary Tool: NMAP

All active scanning in this course is performed with **NMAP**.

- Covers host discovery, port scanning, service/OS fingerprinting, scripting, firewall evasion, and output formatting
- Foundation for understanding any other network scanning tool

---

## What Comes After Active Info Gathering

### Enumeration (Next Course)
- Takes the open ports/services discovered in active info gathering
- Extracts **additional useful information** from those services
- Examples: SMB enumeration, SNMP enumeration, SSH banner grabbing, HTTP enumeration

### Vulnerability Analysis & Threat Modeling
- Uses enumeration results to identify **misconfigurations and CVEs**
- Threat modeling: find the **lowest hanging fruit** — easiest path to exploitation

### Exploitation
- Developing or modifying exploits for identified vulnerabilities
- Covered in its own dedicated course

---

## Why Active Info Gathering Feeds the Entire Pentest

> "Service enumeration, vulnerability analysis and threat modeling, exploitation, and all subsequent phases stem from the information gathered during the active information gathering phase."

- Without knowing what hosts are alive, what ports are open, and what services are running — you cannot enumerate, exploit, or escalate
- The quality of your scan determines the quality of everything that follows

---

## Key Takeaways

- Active info gathering = **directly interacting** with the target (scanning/probing)
- The phase follows passive recon and feeds enumeration, exploitation, and post-exploitation
- Primary activities: **network mapping → host discovery → port scanning → service/OS detection**
- All of this is done primarily with **NMAP** in this course
- Understanding where this phase fits in the methodology ensures you approach it with the right depth and thoroughness
