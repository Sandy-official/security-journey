# Detections — Sigma rules

Detection rules written in [Sigma](https://sigmahq.io/) (vendor-neutral SIEM rules)
plus notes on how I tested them.

| Rule | ATT&CK | File | Status |
|---|---|---|---|
| Suspicious PowerShell encoded command | T1059.001 | [powershell-encoded-command.yml](powershell-encoded-command.yml) | testing |

## Adding a rule

1. Copy an existing `.yml` and change `title`, `id` (new UUID), `description`, `detection`.
2. Validate: `pip install sigma-cli` then `sigma check <file>.yml`.
3. Convert to your SIEM (example):
   - Splunk: `sigma convert -t splunk <file>.yml`
   - Sentinel/KQL: `sigma convert -t kusto <file>.yml`
4. Record the test (benign true-positive / false-positive) in this table.

## Conventions

- One rule per file, kebab-case filename.
- Always set `author`, `date`, `level`, `logsource`, `falsepositives`.
- Map at least one `attack.*` tag.
