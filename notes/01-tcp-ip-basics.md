# TCP/IP & the OSI model

## What it is

Two ways of describing the same network stack:

| OSI (7) | TCP/IP (4) | Examples |
|---|---|---|
| Application / Presentation / Session | Application | HTTP, DNS, TLS, SSH |
| Transport | Transport | TCP, UDP |
| Network | Internet | IP, ICMP |
| Data link / Physical | Link | Ethernet, Wi-Fi, ARP |

OSI is a teaching/reference model; TCP/IP is what the internet actually runs on.

## Why it matters (for security)

- Most attacks are described by *where* in the stack they happen: ARP spoofing (L2), IP spoofing (L3), port scanning (L4), SQLi/prompt injection (L7).
- Packet analysis (Wireshark) is read bottom-up: frame → IP → TCP/UDP → payload.
- Firewalls and segmentation decisions are made per layer (L3/L4 rules vs L7 proxies).

## Key commands / snippets

```bash
ip addr                 # interfaces + IPs (Linux)
ip route                # routing table / default gateway
ss -tulpn               # listening TCP/UDP ports
traceroute 1.1.1.1      # path across L3
dig example.com +short  # DNS (L7)
curl -v https://example.com   # HTTP + TLS handshake
```

## Gotchas

- An "open" port ≠ a vulnerable service — banner and version matter.
- UDP is connectionless: scans and firewalls behave very differently from TCP.
- ICMP being blocked tells you nothing about TCP reachability.

## References

- Wireshark docs — https://www.wireshark.org/docs/
- TODO: add the course/book this came from
