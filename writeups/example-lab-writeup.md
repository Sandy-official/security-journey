---
platform: DVWA
difficulty: low
date: 2026-12-06
tags: [web, sqli, example]
---

# Example writeup — DVWA SQL Injection (Low)

> This is a template/example. Replace with your own lab notes.

## Objective

Extract data from the backend database through the `id` parameter.

## Environment

- DVWA running locally in Docker, security level **Low**
- Tools: browser, Burp Suite (or `curl`)

## Walkthrough

1. Set DVWA security to **Low**.
2. Visit `?id=1` — normal response.
3. Test for injection with `?id=1'` → SQL syntax error leaks the DB error.
4. Confirm column count: `?id=1' ORDER BY 2-- -` (fails at 3).
5. UNION-based extraction:

```sql
' UNION SELECT user(), database()-- -
```

6. Enumerate tables via `information_schema.tables`.

## Findings

- Input is concatenated straight into the query; no parameterisation.
- DB user has broad read access.

## Remediation

- Use prepared statements / parameterised queries.
- Least-privilege DB account; disable verbose SQL errors in production.
- WAF is a mitigation, not a fix.

## Lessons

- `ORDER BY` is the quickest way to find column count.
- Comment syntax differs by DB (`-- -` for MySQL, `--` for MSSQL).
