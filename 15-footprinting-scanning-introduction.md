# Footprinting & Scanning – Course Introduction

**Tags:** #eJPT #ActiveRecon #Nmap #Methodology
**Date:** 2026-04-01
**Instructor:** Alexis Ahmed (Senior Penetration Tester / Red Team Instructor @ INE)

---

## Course Overview

This course covers **active information gathering** — specifically targeting IP addresses and networks — building on the passive information gathering covered in the previous course.

- **Previous course:** Passive information gathering (WHOIS, DNS, Google Dorks, etc.)
- **This course:** Active information gathering via network mapping, host discovery, port scanning, OS/service detection
- **Next course:** Enumeration (extracting useful data from open services)

---

## Topics Covered in This Course

1. **Networking Fundamentals** – OSI model, network layer (IP, ICMP), transport layer (TCP, UDP)
2. **Host Discovery** – Identifying active systems on a network using NMAP
3. **Port Scanning** – Identifying open TCP/UDP ports on active hosts
4. **OS & Service Fingerprinting** – Determining the OS and services running on each host
5. **NMAP Scripting Engine (NSE)** – Introduction to NSE for extracting additional info
6. **Firewall Detection & Evasion** – Detecting stateful firewalls, packet fragmentation evasion
7. **Scan Timing & Performance** – Tuning NMAP speed based on network conditions
8. **Output & Verbosity** – Exporting results for reporting and Metasploit integration

---

## Primary Tool: NMAP

All active scanning in this course is performed with **NMAP**.

### Why NMAP?
- Industry-standard tool used by pen testers, red teamers, defenders, and network engineers
- Extensively documented and battle-tested
- Understanding NMAP sets the foundation for using other tools (Rustscan, Masscan, etc.)

### Other Notable Tools (mentioned for context)
- **Rustscan** – Fast port scanner built on top of NMAP
- **Masscan** – High-speed port scanner
- **Metasploit** – Post-exploitation framework; can import NMAP XML output

---

## Prerequisites

- Basic familiarity with **Windows and Linux** (filesystem, CLI/terminal commands)
- Knowledge of common TCP/UDP ports and their associated services:

| Port | Protocol | Service |
|------|----------|---------|
| 22 | TCP | SSH |
| 80 | TCP | HTTP |
| 443 | TCP | HTTPS |
| 445 | TCP | SMB (common on Windows) |

---

## Learning Objectives

By the end of this course, you will be able to:

1. Understand the importance of **network mapping and port scanning** in a pentest
2. Have a fundamental understanding of the **OSI model** and transport layer protocols (TCP/UDP)
3. **Map networks and discover hosts** using NMAP
4. **Identify open ports** and the services running on them
5. Perform **OS and service fingerprinting** with NMAP
6. **Detect and evade firewalls** using techniques like packet fragmentation
7. **Tune NMAP scan timing** for different network environments
8. Be proficient in NMAP for the active information gathering phase of a pentest

---

## Key Takeaway

> The goal of this course is to make you proficient with **NMAP** for active information gathering: host discovery, port scanning, OS/service detection, and basic firewall evasion — all essential skills for the eJPT certification.
