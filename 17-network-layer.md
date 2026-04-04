# Network Layer (OSI Layer 3)

**Tags:** #eJPT #Networking #IP #IPv4 #IPv6 #ICMP #DHCP #Wireshark
**Date:** 2026-04-01

---

## Overview

The **Network Layer (Layer 3)** of the OSI model is responsible for:
- **Logical addressing** — identifying devices using IP addresses
- **Routing** — determining the optimal path for data between networks
- **Forwarding** — delivering packets to the correct destination, even across different networks

The network layer is what enables the **internet** — it allows your local network to communicate with other networks worldwide via intermediary networks (e.g., your ISP).

---

## Key Protocols at Layer 3

### 1. IP (Internet Protocol)

The central protocol of the internet suite. Two versions are in use:

| Version | Address Size | Format | Notes |
|---------|-------------|--------|-------|
| **IPv4** | 32-bit | `192.168.0.1` (4 octets, dot-separated) | Still predominant |
| **IPv6** | 128-bit | Hexadecimal notation | Developed to address IPv4 exhaustion |

#### IPv4 Functionality

- **Logical Addressing** – IP addresses uniquely identify each device; hierarchically structured using subnets and CIDR notation
- **Packet Structure** – Each packet has a header + payload; header contains source/dest IP, version, TTL, protocol type
- **Fragmentation & Reassembly** – Large packets are fragmented based on MTU (Maximum Transmission Unit); reassembled at destination
- **Addressing Types:**
  - **Unicast** – one-to-one communication
  - **Broadcast** – one-to-all within a subnet
  - **Multicast** – one-to-many (selected group)
- **Subnetting** – Divides a large network into smaller subnetworks (e.g., DMZ vs. internal network)

#### Reserved IPv4 Addresses

| Address | Purpose |
|---------|---------|
| `0.0.0.0/255.255.255.255` | "This network" — the network you're connected to |
| `127.0.0.1` | Localhost (your own machine) |
| `192.168.0.0` | Private network range (RFC 5735) |

> Full spec: RFC 5735

### 2. ICMP (Internet Control Message Protocol)

- Used for **error reporting and diagnostics**
- Works closely with IP (not a replacement — a companion)
- Key ICMP messages:
  - **Echo Request / Echo Reply** — used by the `ping` utility (host discovery)
  - **Traceroute** — maps the network path to a destination
- Critical for **host discovery** in NMAP (`-sn` / ping scan uses ICMP)

### 3. DHCP (Dynamic Host Configuration Protocol)

- **Dynamically assigns IP addresses** to devices on a network
- Before DHCP, IPs had to be assigned manually by a sysadmin
- Commonly enabled on routers for home/office networks — auto-assigns a free IP when a device connects
- Can be configured with lease times and static bindings

---

## IPv4 Header Fields

The IPv4 header contains the following important fields:

| Field | Size | Description |
|-------|------|-------------|
| **Version** | 4 bits | IP version (4 = IPv4, 6 = IPv6) |
| **IHL (Header Length)** | 4 bits | Length of header in 32-bit words (min 5 = 20 bytes, max 15 = 60 bytes) |
| **Type of Service (ToS)** | 8 bits | Priority/flow control for the packet |
| **Total Length** | 16 bits | Total size of packet (header + payload); max 65,535 bytes |
| **Identification** | 16 bits | Used to reassemble fragmented packets (all fragments share same ID) |
| **Flags** | 3 bits | Controls fragmentation: Reserved (bit 0), Don't Fragment / DF (bit 1), More Fragments / MF (bit 2) |
| **TTL (Time to Live)** | 8 bits | Max hops before packet is discarded; decremented by 1 at each router |
| **Protocol** | 8 bits | Identifies Layer 4 protocol: `6` = TCP, `17` = UDP, `1` = ICMP |
| **Source IP Address** | 32 bits | IPv4 address of the sender |
| **Destination IP Address** | 32 bits | IPv4 address of the intended recipient |

---

## Subnetting & CIDR

- **Subnetting** divides a large IP network into smaller, isolated subnetworks
- **CIDR** = Classless Inter-Domain Routing (e.g., `192.168.1.0/24`)
- Example use case: **DMZ (Demilitarized Zone)**
  - DMZ subnet: exposed to internet, hosts web servers / public-facing apps
  - Internal subnet: not exposed to internet, hosts workstations

---

## Practical Demo: Wireshark

**Tool:** Wireshark — network packet analyzer that captures and displays live traffic

### What to Look For
- Open Wireshark, capture on your Ethernet interface
- Browse to a website (e.g., `google.com`) to generate traffic
- Click any TCP packet → bottom pane shows **OSI layers stacked**:
  - **Frame** (Layer 1) — bytes on the wire, encapsulation type = Ethernet
  - **Ethernet** (Layer 2) — source/destination MAC addresses
  - **Internet Protocol** (Layer 3) — version=4, header length, TTL, protocol=TCP, source/dest IP
  - **TCP** (Layer 4) — source/dest ports, flags, sequence numbers

### Key Observations
- **Version field** = 4 → confirms IPv4
- **Protocol field** = TCP (6) → tells the host what to expect at Layer 4
- **Source IP** = your local IP (e.g., `192.168.2.134`)
- **Destination IP** = the web server's public IP
- Packets at each layer are **encapsulated** within the layer below — visible in Wireshark's packet tree

> **Tip:** Use Wireshark to validate your understanding of any NMAP scan — you can see exactly what packets NMAP sends and what the target responds with.

---

## Key Takeaways

- Layer 3 = IP = **logical addressing and routing**
- IPv4 uses 32-bit addresses; IPv6 uses 128-bit
- **ICMP** is used for ping and traceroute — critical for host discovery
- **DHCP** dynamically assigns IPs on a network
- The **IPv4 header** contains TTL, protocol type, source/dest IP — all visible in Wireshark
- **Subnetting** segments a network into logical groups (e.g., DMZ vs. internal)
- Understanding encapsulation helps you read Wireshark output and understand NMAP scan behavior
