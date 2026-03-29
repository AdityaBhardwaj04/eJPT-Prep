# Host Discovery with Nmap

**Tags:** #eJPT #ActiveRecon #Nmap #HostDiscovery #Scanning
**Date:** 2026-03-30

---

## Overview

Once connected to a target network (internal pentest), your first task is to **discover all live hosts**. This is done before port scanning — you need to know what's there before you scan it.

---

## Step 1 — Identify Your Own IP and Subnet

```bash
ip a
# or
ip addr
```

**Example output:** `192.168.2.190/24`
- Your IP: `192.168.2.190`
- Subnet to scan: `192.168.2.0/24` (256 addresses)

---

## Tool 1 — Nmap Ping Sweep (`-sn`)

The `-sn` flag (formerly `-sP`) performs host discovery **without port scanning**.

```bash
# Ping sweep — discover live hosts on a subnet
sudo nmap -sn 192.168.2.0/24
```

**How `-sn` works (as root):**
- Sends ICMP echo request
- Sends TCP SYN to port 443
- Sends TCP ACK to port 80
- Sends ICMP timestamp request

**Output columns:** IP address, latency, MAC address (with vendor resolved)

**Example output:**
```
192.168.2.1    — Xiaomi router (default gateway)
192.168.2.2    — ASRock motherboard (Windows workstation)
192.168.2.190  — Kali Linux (your machine)
Nmap done: 256 IP addresses scanned, 3 hosts up
```

> `sudo` is required — raw packet operations need root privileges.

---

## Tool 2 — netdiscover (ARP-based)

```bash
# Install
sudo apt-get install netdiscover -y

# Discover hosts using ARP on a subnet
sudo netdiscover -i eth0 -r 192.168.2.0/24
```

| Flag | Description |
|---|---|
| `-i` | Network interface to use |
| `-r` | Target subnet range |

**How it works:** Sends ARP requests — maps MAC addresses to IPs. Only works on the **local network segment** (Layer 2).

**When to use netdiscover:** When ICMP is blocked by firewalls — ARP cannot be blocked on a local network.

---

## Comparison

| | Nmap `-sn` | netdiscover |
|---|---|---|
| **Method** | ICMP + TCP probes | ARP requests |
| **Range** | Local and remote | Local network only |
| **Blocked by firewall?** | Possibly (ICMP) | No (ARP) |
| **Output** | IP + MAC + vendor | IP + MAC + vendor |

---

## Key Takeaways

- Always run host discovery **before** port scanning
- `sudo nmap -sn <subnet>/24` is the standard ping sweep command
- Use `ip a` to find your own IP and identify the correct subnet
- `netdiscover` is a good fallback when ICMP is filtered
- Document all discovered IPs — they become your port scan targets
- On a `/24` network, Nmap scans 256 addresses
