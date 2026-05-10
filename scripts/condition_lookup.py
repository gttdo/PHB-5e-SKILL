#!/usr/bin/env python3
"""Look up D&D 5e (2024) conditions and their mechanical effects.

Examples:
    python3 condition_lookup.py paralyzed
    python3 condition_lookup.py grappled
    python3 condition_lookup.py --list
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data" / "conditions.json"


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("name", nargs="?", help="Condition name (case-insensitive)")
    p.add_argument("--list", action="store_true", help="List all conditions")
    p.add_argument("--json", action="store_true", help="Emit JSON")
    args = p.parse_args()

    with open(DATA, "r") as f:
        conditions = json.load(f)

    if args.list or not args.name:
        if args.json:
            print(json.dumps(sorted(conditions.keys())))
        else:
            print("Conditions (%d):" % len(conditions))
            for k in sorted(conditions.keys()):
                print("  - %s" % k)
        return 0

    target = args.name.title()
    if target not in conditions:
        # Try fuzzy
        matches = [k for k in conditions if args.name.lower() in k.lower()]
        if len(matches) == 1:
            target = matches[0]
        else:
            print("Unknown condition: %s" % args.name, file=sys.stderr)
            print("Try: %s" % ", ".join(sorted(conditions.keys())), file=sys.stderr)
            return 2

    info = conditions[target]
    if args.json:
        print(json.dumps({target: info}, indent=2))
    else:
        print("=== %s ===" % target)
        for effect in info["effects"]:
            print("  - %s" % effect)
    return 0


if __name__ == "__main__":
    sys.exit(main())
