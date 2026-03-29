# Port Scanning with Nmap

**Tags:** #eJPT #ActiveRecon #Nmap #PortScanning #Scanning
**Date:** 2026-03-30

---

## Overview

After identifying live hosts, port scanning determines which **TCP/UDP ports are open** and what **services/versions** are running on them. This is the primary enumeration step before exploitation.

---

## Default Nmap Scan

```bash
nmap <target-ip>
```

- Performs a **SYN scan** on the **1,000 most commonly used TCP ports**
- Does NOT scan all 65,535 ports
- Does NOT detect service versions

**Issue with Windows targets:** Windows blocks ICMP by default — Nmap reports "host seems down."

**Fix — skip host discovery:**
```bash
nmap -Pn <target-ip>
```
`-Pn` tells Nmap to skip the ping check and scan directly.

---

## Port Specification

```bash
# Scan a single port
nmap -Pn -p 80 <target-ip>

# Scan multiple specific ports
nmap -Pn -p 80,443,445,3389 <target-ip>

# Scan a port range
nmap -Pn -p 1-10000 <target-ip>

# Scan ALL 65,535 TCP ports
nmap -Pn -p- <target-ip>

# Fast scan — 100 most common ports
nmap -Pn -F <target-ip>
```

---

## Scan Types

### TCP SYN Scan (default, requires root)
```bash
sudo nmap -sS <target-ip>
```
- Default when run as root
- Stealthier — doesn't complete the TCP handshake
- Faster than connect scan

### TCP Connect Scan (no root needed)
```bash
nmap -sT <target-ip>
```
- Completes full TCP handshake
- More visible in logs

### UDP Port Scan
```bash
sudo nmap -sU <target-ip>
```
- Slower than TCP scans
- Important — services like DNS (53), SNMP (161), DHCP (67/68) run on UDP
- All 1,000 ports "open|filtered" means likely no UDP services running

---

## Service & Version Detection

```bash
# Detect service versions on open ports
nmap -Pn -sV <target-ip>

# Fast scan + version detection
nmap -Pn -F -sV <target-ip>
```

Adds a **version column** to output. Example:
```
80/tcp  open  http    HttpFileServer 2.3
445/tcp open  smb     Windows Server 2008 R2 - 2012
3389/tcp open rdp     Microsoft Terminal Services
```

Version info is critical — it allows you to search for **CVEs** against specific software versions.

---

## Operating System Detection

```bash
sudo nmap -Pn -O <target-ip>
```

- Guesses the OS based on open port responses and service banners
- Not always accurate — gives a range (e.g., "Windows Server 2008 R2 to 2012")
- Requires at least one open and one closed port for best accuracy

---

## Default Script Scan (NSE)

```bash
nmap -Pn -sC <target-ip>
```

Runs **Nmap's default scripts** against open ports. Examples:
- `http-favicon`, `http-methods`, `http-server-header`, `http-title` — for port 80
- `rdp-enum-encryption`, `ssl-cert` — for port 3389
- `smb-security-mode`, `smb2-security-mode`, `smb2-time` — for ports 139/445

---

## Aggressive Scan (combines multiple options)

```bash
sudo nmap -Pn -A <target-ip>
```

Equivalent to: `-sV -O -sC` (version detection + OS detection + default scripts)

---

## Verbosity — See Results in Real Time

```bash
nmap -Pn -v <target-ip>
```

Prints discovered open ports immediately instead of waiting for scan completion.

---

## Timing Templates

Control scan speed with `-T<0-5>`:

| Template | Name | Use Case |
|---|---|---|
| `-T0` | Paranoid | IDS evasion (very slow) |
| `-T1` | Sneaky | IDS evasion |
| `-T2` | Polite | Reduced bandwidth |
| `-T3` | Normal | Default |
| `-T4` | Aggressive | Fast — reliable networks |
| `-T5` | Insane | Fastest — may drop packets / trigger DoS on weak hardware |

```bash
# Fast aggressive scan
sudo nmap -Pn -T4 -sV <target-ip>

# Stealthy slow scan (IDS evasion)
sudo nmap -Pn -T1 <target-ip>
```

> **Warning:** `-T5` can cause packet loss or crash switches/routers on production networks.

---

## Saving Scan Output

```bash
# Normal text output
nmap -Pn -sV <target-ip> -oN scan_results.txt

# XML output (importable into Metasploit)
nmap -Pn -sV <target-ip> -oX scan_results.xml

# All formats at once
nmap -Pn -sV <target-ip> -oA scan_results
```

| Flag | Format |
|---|---|
| `-oN` | Normal (human-readable text) |
| `-oX` | XML (for tools like Metasploit) |
| `-oG` | Grepable format |
| `-oA` | All three formats simultaneously |

---

## Common Port Reference

| Port | Protocol | Service |
|---|---|---|
| 80 | TCP | HTTP |
| 443 | TCP | HTTPS |
| 22 | TCP | SSH |
| 21 | TCP | FTP |
| 23 | TCP | Telnet |
| 25 | TCP | SMTP |
| 53 | TCP/UDP | DNS |
| 135 | TCP | MSRPC |
| 139 | TCP | NetBIOS |
| 445 | TCP | SMB |
| 3389 | TCP | RDP (Remote Desktop) |
| 3306 | TCP | MySQL |
| 8080 | TCP | HTTP Proxy / Alt HTTP |

---

## Recommended Workflow

```bash
# 1. Identify your subnet
ip a

# 2. Host discovery
sudo nmap -sn 192.168.1.0/24

# 3. Fast port scan on a discovered target
sudo nmap -Pn -F <target-ip>

# 4. Full TCP scan with service versions
sudo nmap -Pn -p- -sV <target-ip> -oN full_scan.txt

# 5. Aggressive scan for enumeration
sudo nmap -Pn -A -T4 <target-ip> -oA aggressive_scan
```

---

## Key Takeaways

- Use `-Pn` on Windows targets to skip ICMP checks
- `-p-` scans all 65,535 TCP ports; `-F` scans only top 100
- `-sV` reveals service versions — essential for vulnerability research
- `-sC` runs default NSE scripts — extra enumeration for free
- `-A` = `-sV -O -sC` combined — the go-to aggressive scan
- Always save output with `-oN` or `-oA` — you will need it later
- `-oX` XML output can be imported directly into Metasploit
