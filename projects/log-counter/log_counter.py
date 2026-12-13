#!/usr/bin/env python3
"""Count log lines by severity level.

Usage:
    python log_counter.py app.log
    python log_counter.py app.log --json
    cat app.log | python log_counter.py -
"""
from __future__ import annotations

import argparse
import json
import sys
from collections import Counter

LEVELS = ["CRITICAL", "ERROR", "WARN", "INFO", "DEBUG"]


def detect_level(line: str) -> str | None:
    """Return a severity for a line, or None if it can't be determined."""
    stripped = line.strip()
    # JSON-lines logs: parse and read level/severity
    if stripped.startswith("{"):
        try:
            obj = json.loads(stripped)
        except json.JSONDecodeError:
            pass
        else:
            value = str(obj.get("level") or obj.get("severity") or "").upper()
            if value.startswith("WARNING"):
                return "WARN"
            for level in LEVELS:
                if value.startswith(level):
                    return level
            return None
    # Plain-text logs
    upper = stripped.upper()
    for level in LEVELS:
        if level in upper or (level == "WARN" and "WARNING" in upper):
            return level
    return None


def count(stream, json_mode: bool) -> Counter:
    counts: Counter = Counter()
    for line in stream:
        level = detect_level(line)
        if level is None:
            counts["UNKNOWN"] += 1
            continue
        counts[level] += 1
    return counts


def main() -> int:
    parser = argparse.ArgumentParser(description="Count log lines by severity level.")
    parser.add_argument("path", help="log file path, or - for stdin")
    parser.add_argument("--json", action="store_true", help="emit JSON instead of a table")
    args = parser.parse_args()

    if args.path == "-":
        counts = count(sys.stdin, args.json)
    else:
        try:
            with open(args.path, encoding="utf-8", errors="replace") as fh:
                counts = count(fh, args.json)
        except OSError as exc:
            print(f"error: {exc}", file=sys.stderr)
            return 1

    if args.json:
        print(json.dumps(dict(counts), indent=2))
        return 0

    total = 0
    for level in LEVELS + ["UNKNOWN"]:
        if counts[level]:
            print(f"{level:<10}{counts[level]:>6}")
            total += counts[level]
    print("-" * 16)
    print(f"{'TOTAL':<10}{total:>6}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
