# cloudtrail-parser

Parse AWS CloudTrail JSON logs and summarise the interesting stuff.

## Goal

Given one or more CloudTrail `.json` files, print:

- Event counts by `eventName` and `eventSource`
- IAM / security-relevant events (e.g. `CreateAccessKey`, `AttachUserPolicy`, `StopLogging`)
- Failures (`errorCode` present), with source IP and user agent

## Planned usage

```bash
python cloudtrail_parser.py logs/*.json
python cloudtrail_parser.py logs/*.json --suspicious
```

## Status

Not started. TODO:

- [ ] Load both `Records` arrays and gzipped `.json.gz`
- [ ] Table output + `--json`
- [ ] A `--suspicious` filter with a small event allowlist
