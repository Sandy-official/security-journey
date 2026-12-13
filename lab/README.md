# lab

Artifacts referenced by writeups and reports.

```
lab/
├── screenshots/   # PNGs referenced as ../lab/screenshots/<name>.png
└── tests/         # detection test data, sample logs, payloads
```

Naming: `<writeup>-<nn>.png`, e.g. `htb-blue-01.png`.

Tips:

- Redact usernames, IPs, tokens, and flags before committing screenshots.
- Keep sample logs small; add large captures to `.gitignore` (already excludes `*.pcap`).
