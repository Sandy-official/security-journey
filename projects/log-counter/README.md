# log-counter

Count log lines by severity level. Works on plain-text logs (looks for
`ERROR`, `WARN`, `INFO`, `DEBUG`, `CRITICAL`) and on JSON-lines logs (reads the
`level`/`severity` field).

## Usage

```bash
python log_counter.py app.log
python log_counter.py app.log --json
cat app.log | python log_counter.py -
```

Sample output:

```
CRITICAL     2
ERROR       14
WARN        31
INFO       502
DEBUG      120
----------------
TOTAL      669
```

## Notes

- No dependencies (stdlib only), Python 3.8+.
- TODO: add `--since`/`--until` time filtering.
- TODO: allow custom severity names via `--levels`.
