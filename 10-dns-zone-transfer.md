# DNS Zone Transfers

**Tags:** #eJPT #ActiveRecon #DNS #Enumeration
**Date:** 2026-03-30

---

## What is DNS?

DNS (Domain Name System) resolves domain names to IP addresses. When you type `google.com`, your browser queries a DNS server which returns the IP address of the web server.

**Common public DNS servers:**
- Cloudflare: `1.1.1.1`
- Google: `8.8.8.8`

---

## DNS Record Types

| Record | Resolves |
|---|---|
| **A** | Domain/hostname → IPv4 address |
| **AAAA** | Domain/hostname → IPv6 address |
| **NS** | Domain → Name server |
| **MX** | Domain → Mail server |
| **CNAME** | Alias → Canonical domain name |
| **TXT** | Text info (SPF, site verification, etc.) |
| **SOA** | Start of Authority — domain authority record |
| **SRV** | Service records |
| **PTR** | IP address → hostname (reverse lookup) |
| **HINFO** | Host information |

---

## What is a DNS Zone Transfer?

A **zone transfer** (AXFR) is a mechanism for replicating DNS zone files between servers. When misconfigured, it allows anyone to request a full copy of all DNS records for a domain from the name server.

**What you can find:**
- All subdomains (including internal ones)
- Internal IP addresses
- Mail server addresses
- CNAME aliases
- Infrastructure layout

> This is **active reconnaissance** — you are directly querying the target's DNS server.

---

## The /etc/hosts File

Local DNS override file present on all operating systems.

```bash
# View hosts file
cat /etc/hosts

# Edit hosts file (map custom domain to IP)
sudo nano /etc/hosts
# Add: 192.168.1.1    router.admin
```

Changes only apply locally — not on the internet.

---

## Tool 1 — dnsrecon (Passive DNS lookup)

```bash
# Standard DNS record enumeration
dnsrecon -d zonetransfer.me

# Attempt zone transfer with dnsrecon
dnsrecon -d zonetransfer.me -t axfr
```

---

## Tool 2 — dnsenum (Automated zone transfer + brute force)

```bash
# Full scan including zone transfer attempt
dnsenum zonetransfer.me

# Zone transfer only (suppress brute force)
dnsenum --noreverse -o output.xml zonetransfer.me
```

**What dnsenum does automatically:**
1. Enumerates all DNS records (A, MX, NS, TXT)
2. Attempts zone transfer on each name server
3. Falls back to DNS brute force if zone transfer fails

**Example finding from successful zone transfer:**
- `canberraoffice.zonetransfer.me` → internal IP (not accessible from internet)
- `internal.zonetransfer.me` → confirms internal network record exposure
- `staging.zonetransfer.me` → CNAME alias to another domain

---

## Tool 3 — dig (Manual zone transfer)

```bash
# Syntax
dig axfr @<nameserver> <domain>

# Example — find name servers first
dnsrecon -d zonetransfer.me

# Then perform the zone transfer against a specific NS
dig axfr @nsztm1.digi.ninja zonetransfer.me
dig axfr @nsztm2.digi.ninja zonetransfer.me
```

**Why use dig over dnsenum?**
- More precise — no automatic brute force
- Cleaner output
- Full control over which name server to target

---

## Tool 4 — fierce (DNS brute force)

```bash
# Basic scan with zone transfer attempt + brute force fallback
fierce --domain zonetransfer.me

# Target a specific domain
fierce --domain hackasploit.org
```

- Attempts zone transfer first; falls back to brute force
- Useful for identifying subdomains not found passively
- Slower — use after passive methods are exhausted

---

## Zone Transfer Failure

If zone transfer is **disabled** (properly secured):

```bash
dnsenum hackasploit.org
# Output: zone transfer failed — falls back to brute force
```

- Cloudflare and major CDNs disable zone transfers by default
- Failure is expected on production sites
- Test on `zonetransfer.me` for practice (explicitly permitted)

---

## Key Takeaways

- DNS zone transfer (`AXFR`) is an **active recon** technique
- A successful zone transfer exposes **all DNS records** including internal subdomains and IPs
- `dig axfr` gives the most precise, controlled zone transfer
- `dnsenum` automates the process but also triggers brute force
- `zonetransfer.me` is a legal practice target
- If zone transfer fails → use `fierce` or `dnsenum` for DNS brute force
- Internal IPs found via DNS reveal the target's private network layout
