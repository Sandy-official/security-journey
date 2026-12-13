---
incident: 1
title: Example — phishing leading to credential theft
date: 2026-12-06
severity: medium
status: closed
tags: [phishing, identity, example]
---

# Incident 1 — Example: phishing → credential theft

> Fictional example so the format is clear. Replace with a real lab/simulation.

## Executive summary

A user received a phishing email impersonating the IT helpdesk and entered their
credentials on a lookalike login page. Sign-in logs showed access from a new
country shortly after. The account was disabled, password reset, and MFA enforced.
No data exfiltration was observed.

## Timeline

| Time (UTC) | Event |
|---|---|
| 09:12 | Phishing email delivered |
| 09:20 | User submits credentials to lookalike domain |
| 09:41 | Successful sign-in from unusual ASN |
| 09:44 | Impossible-travel alert fires |
| 10:05 | Account disabled, sessions revoked |
| 11:30 | User contacted and re-educated |

## Detection

- Rule: sign-in from new country within 30 min of previous sign-in.
- Source: identity provider risk alerts.

## Analysis

- Sender domain: `micros0ft-support[.]example` (typosquat).
- Landing page harvested credentials and forwarded to a real login to avoid suspicion.
- MFA prompt was not approved, so the attacker could not complete MFA.

## Impact

- One account compromised (no MFA bypass).
- No mailbox rules created, no data downloaded.

## Response

1. Disabled account, revoked refresh tokens/sessions.
2. Reset password, re-enrolled MFA.
3. Blocked sender domain and URL at the mail gateway.
4. Searched for other recipients of the same campaign (2 found, quarantined).

## Recommendations

- Enforce phishing-resistant MFA (FIDO2) for privileged users.
- External-sender banner on all inbound mail.
- Repeat awareness training; add "report phish" button.

## Lessons learned

- MFA stopped full account takeover — but credentials alone would have been enough
  against legacy auth.
