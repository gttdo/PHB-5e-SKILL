#!/usr/bin/env python3
"""Browse D&D 2024 feats by category or name.

Examples:
    python3 feat_lookup.py --category Origin
    python3 feat_lookup.py --name savage
    python3 feat_lookup.py --list
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data" / "feats.json"

CATEGORIES = ["Origin", "General", "Fighting Style", "Epic Boon"]


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--category", choices=CATEGORIES, help="Filter by feat category")
    p.add_argument("--name", help="Search by name fragment (case-insensitive)")
    p.add_argument("--list", action="store_true", help="List all feats")
    p.add_argument("--json", action="store_true", help="Emit JSON")
    args = p.parse_args()

    with open(DATA, "r") as f:
        feats = json.load(f)

    matches = {}
    for name, info in feats.items():
        if args.category and info["category"] != args.category:
            continue
        if args.name and args.name.lower() not in name.lower():
            continue
        matches[name] = info

    if not matches:
        print("No feats found.")
        return 0

    if args.json:
        print(json.dumps(matches, indent=2))
        return 0

    by_cat = {}
    for name, info in matches.items():
        by_cat.setdefault(info["category"], []).append((name, info))

    for cat in CATEGORIES:
        if cat not in by_cat:
            continue
        print("=== %s ===" % cat)
        for name, info in sorted(by_cat[cat]):
            star = " *" if info.get("repeatable") else ""
            prereq = (" (Prereq: %s)" % info["prerequisite"]) if info.get("prerequisite") else ""
            print("  %s%s%s" % (name, star, prereq))
            print("    %s" % info["summary"])
        print()
    return 0


if __name__ == "__main__":
    sys.exit(main())
