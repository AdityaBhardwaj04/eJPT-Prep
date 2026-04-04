# Transport Layer (OSI Layer 4)

**Tags:** #eJPT #Networking #TCP #UDP #Ports #ThreeWayHandshake #Wireshark
**Date:** 2026-04-01

---

## Overview

The **Transport Layer (Layer 4)** of the OSI model:
- Facilitates **end-to-end communication** between two devices
- Handles **error detection, flow control, and segmentation** of data
- Operates on top of the Network Layer (IP)
- Primary protocols: **TCP** and **UDP**

Understanding this layer is critical for pen testers because:
- Most services run on TCP or UDP ports
- NMAP operates at this layer to discover open ports
- TCP flags are the basis of many NMAP scan types (SYN scan, ACK scan, FIN scan, etc.)

---

## TCP vs UDP — Quick Comparison

| Feature | TCP | UDP |
|---------|-----|-----|
| Connection | Connection-oriented (3-way handshake) | Connectionless |
| Reliability | Reliable — guarantees delivery and order | Unreliable — no guarantee |
| Retransmission | Yes — retransmits lost segments | No |
| Header Size | Larger (higher overhead) | Smaller (lower overhead) |
| Speed | Slower (due to handshake and acks) | Faster |
| Use Cases | Web (HTTP/HTTPS), email, FTP, SSH | DNS, DHCP, VoIP, streaming, gaming |

---

## TCP (Transmission Control Protocol)

### Characteristics
- **Connection-oriented** — must establish a connection (virtual circuit) before any data transfer
- **Reliable** — uses acknowledgements (ACKs) and retransmission of lost/corrupted segments
- **Ordered data transfer** — segments are reordered before being passed to higher layers if they arrive out of sequence

### TCP Three-Way Handshake

Before any data can be sent, TCP requires a **three-step handshake** to establish a connection:

```
Client                          Server
  |  ---- SYN (seq=0) ------->  |   Step 1: Client sends SYN (synchronize)
  |  <-- SYN-ACK (seq=0,ack=1)  |   Step 2: Server responds SYN-ACK
  |  ---- ACK (ack=1) ------->  |   Step 3: Client sends ACK → connection established
  |                              |
  |  ===== DATA TRANSFER ====>  |
```

| Step | Flags Set | Description |
|------|-----------|-------------|
| SYN | `SYN=1, ACK=0, FIN=0` | Client initiates connection; includes Initial Sequence Number (ISN) |
| SYN-ACK | `SYN=1, ACK=1, FIN=0` | Server acknowledges + sends its own ISN |
| ACK | `SYN=0, ACK=1, FIN=0` | Client confirms → TCP session established |

> Only after the 3-way handshake completes can HTTP, SSH, or any TCP-based protocol exchange data.

### TCP Header Fields

| Field | Size | Description |
|-------|------|-------------|
| **Source Port** | 16 bits | Port from which the connection originates |
| **Destination Port** | 16 bits | Port being connected to on the remote host |
| **Sequence Number** | 32 bits | Tracks the order of segments |
| **Acknowledgement Number** | 32 bits | Confirms receipt of data |
| **TCP Flags** | 6 bits (each 1 bit) | Control flags (see below) |

### TCP Control Flags

| Flag | Name | Purpose |
|------|------|---------|
| **SYN** | Synchronize | Initiates a connection |
| **ACK** | Acknowledge | Acknowledges received data |
| **FIN** | Finish | Initiates connection termination |
| **RST** | Reset | Abruptly resets/terminates a connection |
| **PSH** | Push | Tells receiver to pass data to application immediately |
| **URG** | Urgent | Marks data as urgent |

> For pen testing: **SYN, ACK, FIN, RST** are the most important flags. Different NMAP scan types manipulate these flags to probe how a target responds.

### TCP Port Ranges

| Range | Name | Description | Examples |
|-------|------|-------------|---------|
| **0 – 1023** | Well-Known Ports | Reserved for standardized services (IANA) | 22 SSH, 80 HTTP, 443 HTTPS, 21 FTP, 23 Telnet, 25 SMTP, 110 POP3 |
| **1024 – 49151** | Registered Ports | Assigned by IANA to vendors/applications | 3389 RDP, 3306 MySQL, 8080 HTTP-alt, 27017 MongoDB |
| **49152 – 65535** | Dynamic/Private | Ephemeral ports used by clients | Randomly assigned client-side source ports |

> Max port number in TCP/IP: **65,535**

---

## UDP (User Datagram Protocol)

### Characteristics
- **Connectionless** — no handshake, no session, no state
- **Unreliable** — no guaranteed delivery, no retransmission
- **Faster and lower overhead** — smaller header, no handshake delay
- **Stateless** — each UDP datagram is independent; no sequence tracking

### When UDP is Used
- Real-time applications where low latency matters more than reliability:
  - **VoIP** (e.g., SIP)
  - **Video/audio streaming**
  - **Online gaming**
  - **DNS** — fast lookups (uses UDP port 53)
  - **DHCP** — dynamic IP assignment

### Common UDP Protocols

| Protocol | Port | Use |
|---------|------|-----|
| DNS | 53 | Domain name resolution |
| DHCP | 67/68 | Dynamic IP assignment |
| SNMP | 161 | Network monitoring |
| VoIP/SIP | 5060 | Voice over IP |

---

## Practical Demo: Viewing TCP Connections (netstat)

### On Linux
```bash
netstat -atp
```
- Lists all active TCP connections with process names and PIDs

### On Windows
```bash
netstat -ao
```
- Lists all active TCP connections with Process IDs (PIDs)

**States to know:**
- `ESTABLISHED` — active connection
- `TIME_WAIT` — connection termination has been requested but not yet closed

---

## Practical Demo: Wireshark – TCP Three-Way Handshake

1. Open Wireshark, start capturing on your network interface
2. Open a browser and navigate to any HTTPS website (e.g., `google.com`)
3. Stop the capture and filter: `tcp`
4. Look at the **Info** column — you will see: `SYN`, `SYN-ACK`, `ACK`

### What to Observe in Wireshark

**SYN packet (client → server):**
- Source port: random (client-chosen ephemeral port)
- Destination port: `443`
- Flags: `SYN=1`, all others `0`
- Sequence number: `0` (relative)

**SYN-ACK packet (server → client):**
- Source port: `443`
- Destination port: client's ephemeral port
- Flags: `SYN=1, ACK=1`
- Sequence number: `0`, Acknowledgement number: `1`

**ACK packet (client → server):**
- Flags: `ACK=1` only
- Sequence number: `1`
- → TCP connection is now **ESTABLISHED**

**After the handshake:**
- TLS layer appears (Session Layer, Layer 5) — only starts after TCP is established
- Push + ACK flags appear as data is transmitted

> Tip: You can see TLS (Layer 5 / Session Layer) appear immediately after the 3-way handshake completes — this is the `Client Hello` in the TLS handshake.

---

## Relevance to NMAP

Different NMAP scan types exploit TCP flag behavior:

| NMAP Scan Type | Flags Sent | Why |
|----------------|-----------|-----|
| **SYN Scan** (`-sS`) | SYN only | Doesn't complete handshake — "half-open" — stealthier |
| **Connect Scan** (`-sT`) | Full 3-way handshake | Completes TCP connection — less stealthy |
| **ACK Scan** (`-sA`) | ACK only | Used to map firewall rules |
| **FIN/NULL/Xmas Scans** | FIN / none / FIN+URG+PSH | Probe how targets respond to unusual flag combinations |

Understanding TCP flags = understanding why NMAP behaves the way it does.

---

## Key Takeaways

- **TCP** = reliable, connection-oriented, ordered — 3-way handshake (SYN → SYN-ACK → ACK)
- **UDP** = fast, connectionless, unreliable — used for DNS, DHCP, VoIP, streaming
- **TCP flags** (SYN, ACK, FIN, RST) are the foundation of NMAP scan types
- Port range: 0–65535; well-known ports are 0–1023
- Use `netstat -atp` (Linux) or `netstat -ao` (Windows) to view active TCP connections
- Wireshark lets you visually confirm the 3-way handshake and see all OSI layers encapsulated
