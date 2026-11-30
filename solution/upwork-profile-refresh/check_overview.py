#!/usr/bin/env python3
"""Guardrail for the daily Upwork profile refresh.

The agent may only reorder existing content and update the trailing dd.mm.yy date.
This script fails (exit 1) if any word was added or removed, or if a length limit is exceeded.

Usage:
  python3 check_overview.py OLD_OVERVIEW.txt NEW_OVERVIEW.txt [--old-title TEXT --new-title TEXT]
"""

import argparse
import re
import sys
from collections import Counter
from pathlib import Path

OVERVIEW_LIMIT = 5000
TITLE_LIMIT = 70
DATE_TOKEN = re.compile(r"^\d{2}\.\d{2}\.\d{2}$")
EDGE_PUNCTUATION = ".,;:!?()[]\"'«»"


def tokenize(text: str) -> Counter[str]:
    tokens: Counter[str] = Counter()
    for raw in text.split():
        token = raw.strip(EDGE_PUNCTUATION).lower()
        if token and not DATE_TOKEN.match(raw.strip()):
            tokens[token] += 1
    return tokens


def extract_dates(text: str) -> list[str]:
    return [raw.strip() for raw in text.split() if DATE_TOKEN.match(raw.strip())]


def diff_words(old: Counter[str], new: Counter[str]) -> tuple[Counter[str], Counter[str]]:
    return old - new, new - old


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("old_overview", type=Path)
    parser.add_argument("new_overview", type=Path)
    parser.add_argument("--old-title")
    parser.add_argument("--new-title")
    args = parser.parse_args()

    old_text = args.old_overview.read_text(encoding="utf-8")
    new_text = args.new_overview.read_text(encoding="utf-8")
    errors: list[str] = []

    removed, added = diff_words(tokenize(old_text), tokenize(new_text))
    if removed:
        errors.append(f"overview: words removed: {dict(removed)}")
    if added:
        errors.append(f"overview: words added: {dict(added)}")
    if len(new_text) > OVERVIEW_LIMIT:
        errors.append(f"overview: {len(new_text)} chars > {OVERVIEW_LIMIT}")
    if old_text.strip() == new_text.strip():
        errors.append("overview: unchanged")

    new_dates = extract_dates(new_text)
    if len(new_dates) != 1:
        errors.append(f"overview: expected exactly one dd.mm.yy date, found {new_dates}")

    if (args.old_title is None) != (args.new_title is None):
        errors.append("title: pass both --old-title and --new-title or neither")
    elif args.old_title is not None and args.new_title is not None:
        t_removed, t_added = diff_words(tokenize(args.old_title), tokenize(args.new_title))
        if t_removed or t_added:
            errors.append(f"title: word set changed (removed {dict(t_removed)}, added {dict(t_added)})")
        if len(args.new_title) > TITLE_LIMIT:
            errors.append(f"title: {len(args.new_title)} chars > {TITLE_LIMIT}")
        if args.old_title.strip() == args.new_title.strip():
            errors.append("title: unchanged")

    print(f"overview length: {len(old_text)} -> {len(new_text)} (limit {OVERVIEW_LIMIT})")
    print(f"date in new overview: {new_dates}")
    if errors:
        print("FAIL")
        for error in errors:
            print(f"  - {error}")
        return 1
    print("PASS: only order and date changed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
