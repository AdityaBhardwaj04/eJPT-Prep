# Host Discovery Techniques

**Tags:** #eJPT #HostDiscovery #Nmap #ICMP #ARP #TCP #PingSweep
**Date:** 2026-04-01

---

## Overview

Host discovery is the **first step in network mapping** — before you can scan ports or fingerprint services, you need to know which hosts are actually alive on the network.

The choice of technique depends on:
- Network characteristics (local vs. remote)
- Stealth requirements
- Security devices in place (firewalls, IDS)
- Goals of the penetration test

> There is no one-size-fits-all technique — effective host discovery often requires combining multiple methods.

---

## Host Discovery Techniques

### 1. ICMP Ping Sweep (Ping Scan)

- Sends **ICMP Echo Requests** to each IP in a range
- If a host is alive, it responds with an **ICMP Echo Reply**
- The traditional method — available on Windows, Linux, and macOS via the `ping` command

**Pros:**
- Widely supported
- Fast and simple

**Cons:**
- **Windows Firewall blocks ICMP by default** — Windows hosts online may appear dead
- Easily detected — IDS/IPS systems alert on unusual ICMP traffic volumes
- Unreliable on hardened or filtered networks

> Relying only on ping sweeps will cause you to **miss Windows hosts** with the firewall enabled.

---

### 2. ARP Scanning

- Sends **ARP (Address Resolution Protocol) requests** to identify hosts on a **local network**
- Only works within the **same broadcast domain** (same local network/subnet)
- Requires physical or VPN connection to the target network

**Pros:**
- Very reliable on local networks — ARP cannot be blocked by host firewalls
- Works regardless of OS firewall settings

**Cons:**
- Does **not work across routed networks** — local only

**Use case:** Internal network pen tests where you are connected to the same LAN/subnet as the targets.

---

### 3. TCP SYN Ping (Half-Open / Stealth Scan)

- Sends a **TCP packet with the SYN flag set** to a specific port (commonly port 80)
- If the host is alive → responds with **SYN-ACK**
- NMAP then sends **RST** (reset) — does NOT complete the 3-way handshake
- This is why it's called **"half-open"** or **"stealth scan"**

**Pros:**
- Stealthier than ICMP ping
- May bypass firewalls that allow outbound TCP connections
- Faster than a full connect scan

**Cons:**
- Some hosts may not respond to SYN on the default probed port
- Firewalls and security devices can still affect results
- Can specify alternate ports in NMAP to improve effectiveness

> In NMAP this is the `-PS` option for host discovery (TCP SYN ping), or `-sS` for a full SYN port scan.

---

### 4. UDP Ping

- Sends **UDP packets** to a specific port to check if a host is alive
- Useful for hosts that don't respond to ICMP or TCP probes

**Pros:**
- Can discover hosts that block ICMP and TCP

**Cons:**
- Slower — UDP responses are less predictable
- Results can be ambiguous

---

### 5. TCP ACK Ping

- Sends a **TCP packet with only the ACK flag set** to a specific port
- Does **not** follow the normal TCP handshake
- If a **TCP RST** is received → host is alive (the host is rejecting the unexpected ACK)
- Expects no response from open ports — RST from any port confirms liveness

**Use case:** Bypassing stateless firewalls that allow established TCP traffic.

---

### 6. SYN-ACK Ping

- Sends a **TCP SYN-ACK packet** to a specific port
- If a **TCP RST** is received → host is alive
- Similar logic to ACK ping — leverages how TCP behaves with unexpected packets

---

## Technique Comparison

| Technique | Protocol | Requires Local Access | Stealthiness | Blocked by Windows FW |
|-----------|---------|----------------------|-------------|----------------------|
| ICMP Ping Sweep | ICMP | No | Low | Yes (by default) |
| ARP Scan | ARP | Yes (same subnet) | Medium | No |
| TCP SYN Ping | TCP | No | High | Sometimes |
| UDP Ping | UDP | No | Medium | Varies |
| TCP ACK Ping | TCP | No | Medium | Varies |
| SYN-ACK Ping | TCP | No | Medium | Varies |

---

## Why Multiple Techniques Matter

No single technique is perfect:
- ICMP is blocked by Windows Firewall
- ARP only works locally
- TCP probes can be affected by port-specific filtering

NMAP allows you to **combine and specify** host discovery techniques to maximize coverage. In the next video, ping sweeps are explored in depth — including demonstrating their limitations against Windows hosts.

---

## Tool: NMAP Host Discovery Options (Preview)

| NMAP Flag | Technique |
|-----------|-----------|
| `-sn` | Ping scan (no port scan) — host discovery only |
| `-PE` | ICMP echo request |
| `-PS[port]` | TCP SYN ping (default port 80) |
| `-PA[port]` | TCP ACK ping |
| `-PU[port]` | UDP ping |
| `-PR` | ARP ping (auto-used on local networks) |

---

## Key Takeaways

- Host discovery = identifying **which IPs have live hosts** before doing anything else
- **ICMP ping sweep** is the classic method but is unreliable against Windows hosts with default firewall settings
- **ARP scanning** is the most reliable on local networks
- **TCP SYN ping** is stealthier and works across routed networks
- NMAP supports all of these techniques and allows combining them
- The right technique depends on the **network, OS, firewall config, and stealth requirements**
