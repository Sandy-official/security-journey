# Security Journey

A running log of my hands-on security learning — notes, lab writeups, incident reports, detection rules, and small projects.

> Work in progress. New entries get added as I finish labs and build things.

## What's inside

| Folder | Contents |
|---|---|
| `notes/` | Topic notes (networking, web, cloud, detection, etc.) |
| `writeups/` | Lab / CTF / room writeups |
| `reports/` | Incident reports (blue-team style) |
| `detections/` | Sigma detection rules + testing notes |
| `projects/` | Self-contained tools I've built |
| `lab/` | Screenshots and test artifacts referenced by writeups |
| `blog/` | Longer-form posts |

## Layout

```
security-journey/
├── README.md
├── notes/          # topic notes
├── writeups/       # lab writeups
├── reports/        # incident reports
├── detections/     # Sigma rules + README
├── projects/       # log-counter, cloudtrail-parser, llm-injection
├── lab/            # screenshots, tests
└── blog/           # lab.md, llm-security.md
```

## Conventions

- **Notes:** `notes/NN-topic-name.md` (zero-padded, kebab-case) — e.g. `notes/01-tcp-ip-basics.md`.
- **Writeups:** `writeups/platform-lab-name.md` — e.g. `writeups/htb-blue.md`.
- **Reports:** `reports/incident-N-short-name.md` — e.g. `reports/incident-1-phishing.md`.
- **Detections:** `detections/rule-name.yml` — Sigma format, one rule per file.
- Every folder has a `README.md` that acts as its index. Add a row when you add a file.
- Reference lab screenshots with relative paths, e.g. `../lab/screenshots/blue-01.png`.

## Progress

- [ ] 20+ topic notes
- [ ] 15+ lab writeups
- [ ] 5 incident reports
- [ ] 5 Sigma detection rules
- [ ] 3 projects (`log-counter`, `cloudtrail-parser`, `llm-injection`)

## Repository

Published at **https://github.com/Sandy-official/security-journey**.

```powershell
git clone https://github.com/Sandy-official/security-journey.git
cd security-journey
```

Commit author for this repo is set locally to `Sachin Aryal <107865321+Sandy-official@users.noreply.github.com>`.
To change it:

```powershell
git config user.name  "Your Name"
git config user.email "you@example.com"
git commit --amend --reset-author --no-edit
```
