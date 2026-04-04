# Nmap Scripting Engine (NSE)

**Tags:** #eJPT #Nmap #NSE #Enumeration #ServiceDetection
**Date:** 2026-04-02

---

## Overview

The **Nmap Scripting Engine (NSE)** extends Nmap's capabilities by allowing scripts to automate tasks like enumeration, vulnerability detection, brute forcing, and exploitation. It bridges the gap between port scanning and full enumeration.

---

## What is NSE?

- NSE scripts are written in **Lua**
- Scripts have the `.nse` extension
- Located at: `/usr/share/nmap/scripts/`
- Prepackaged with Nmap — community-verified and approved

```bash
ls /usr/share/nmap/scripts/
ls /usr/share/nmap/scripts/ | grep http    # Filter by service
```

---

## Script Categories

| Category | Purpose |
|----------|---------|
| `auth` | Authentication and credential-related scripts |
| `broadcast` | Discover hosts via broadcast/multicast |
| `brute` | Brute force password/credential attacks |
| `default` | Safe, useful scripts — run automatically with `-sC` |
| `discovery` | Information gathering and enumeration |
| `exploit` | Scripts that actively exploit vulnerabilities |
| `safe` | Non-intrusive, safe to run |

> During **active info gathering / enumeration**, stick to `default` and `safe` categories. Avoid `exploit` and `brute` until the exploitation phase.

---

## Running NSE

### Default Script Scan (`-sC`)
Runs all scripts in the `default` category that match detected services:
```bash
nmap -Pn -sS -sC -p- -T4 <target-ip>
```

### Combined with version and OS detection:
```bash
nmap -Pn -sS -sV -sC -O -p- -T4 <target-ip>
# Or shorthand:
nmap -Pn -sS -A -p- -T4 <target-ip>
```

### Run a specific script:
```bash
nmap --script=<script-name> <target-ip>
nmap --script=mongodb-info <target-ip>
```
> No `.nse` extension needed when specifying scripts.

### Run multiple scripts:
```bash
nmap --script=memcached-info,ftp-anon <target-ip>
```

### Run all scripts matching a pattern (wildcard):
```bash
nmap --script=ftp* <target-ip>      # All FTP scripts
nmap --script=http* <target-ip>     # All HTTP scripts
```

### Limit to specific port:
```bash
nmap --script=mongodb-info -p 6421 <target-ip>
```

### Get help / check script category:
```bash
nmap --script-help=<script-name>
nmap --script-help=mongodb-databases
```

---

## Lab Example — Identifying OS via NSE

Standard OS detection (`-O`) was inconclusive. Running the default script scan revealed:

**MongoDB databases script** (`mongodb-databases`) — in `default`, `discovery`, `safe` categories — returned:
```
MongoDB databases:
  hostInfo:
    os: Linux
    dist: Ubuntu 14.04
    kernel: 2.6.32
    arch: x86_64
    systemTime: ...
```

This conclusively identified the **Linux distribution and kernel version** — something `-O` couldn't do — because the MongoDB service exposed system info in its default responses.

> **Key insight:** Misconfigured or verbose services often leak OS/distribution info. NSE exploits this without any exploitation.

---

## Other Scripts from the Lab

### Memcached Info
```bash
nmap --script=memcached-info <target-ip>
```
- Not in `default` category (must run explicitly)
- Returns: process ID, server time, architecture, connection count, **authentication status**
- No auth = potential access vector

### FTP Scripts
```bash
ls /usr/share/nmap/scripts/ | grep ftp
nmap --script=ftp-anon -p <ftp-port> <target-ip>   # Check anonymous login
```

---

## Aggressive Scan (`-A`)

Combines four options in one flag:
- `-O` (OS detection)
- `-sV` (version detection)
- `-sC` (default script scan)
- `--traceroute`

```bash
nmap -Pn -sS -A -p- -T4 <target-ip>
```

> From the man page: *"aggressive scan... presently enables OS detection, version scanning, script scanning and traceroute"*. Note: requires root for OS detection and traceroute.

---

## Workflow Summary

```bash
# Full comprehensive scan
nmap -Pn -sS -A -p- -T4 <target-ip>

# After identifying open ports, run targeted NSE scripts
nmap --script=mongodb-info -p 6421 <target-ip>
nmap --script=memcached-info -p 41288 <target-ip>
nmap --script=ftp-anon -p 55413 <target-ip>

# Check if a script is safe before running
nmap --script-help=<script-name>
```

---

## Notes

- NSE will be covered in depth in the **Enumeration course** (next course after this)
- The `default` category is the safe starting point — scripts here are non-intrusive and run automatically when services match
- Info gathered here (versions, OS, open databases) directly feeds into vulnerability analysis and exploitation
