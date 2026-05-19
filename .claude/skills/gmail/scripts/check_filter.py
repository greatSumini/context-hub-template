#!/usr/bin/env python3
"""
filter-prefs.json 기반 메일 알림 필터 판정 스크립트.

Usage:
    python3 check_filter.py --from "no-reply@accounts.google.com" --subject "Security alert"

Exit codes:
    0 - always_inbox (반드시 알림)
    1 - ignore (알림 건너뜀)
    2 - notify (기본 동작, 알림 전송)

Stdout: "always_inbox" | "ignore" | "notify"
"""

import argparse
import json
import sys
from pathlib import Path

PREFS_PATH = Path(__file__).parent.parent / "data" / "filter-prefs.json"


def match(rule: dict, sender: str, subject: str) -> bool:
    if rule.get("from", "").lower() not in sender.lower():
        return False
    subject_contains = rule.get("subject_contains")
    if subject_contains and subject_contains.lower() not in subject.lower():
        return False
    return True


def check(sender: str, subject: str) -> str:
    prefs = json.loads(PREFS_PATH.read_text())

    for rule in prefs.get("always_inbox", []):
        if match(rule, sender, subject):
            return "always_inbox"

    for rule in prefs.get("ignore", []):
        if match(rule, sender, subject):
            return "ignore"

    return "notify"


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--from", dest="sender", required=True)
    parser.add_argument("--subject", required=True)
    args = parser.parse_args()

    result = check(args.sender, args.subject)
    print(result)

    exit_codes = {"always_inbox": 0, "ignore": 1, "notify": 2}
    sys.exit(exit_codes[result])
