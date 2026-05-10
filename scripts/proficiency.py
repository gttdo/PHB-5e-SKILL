#!/usr/bin/env python3
"""Quick lookup of Proficiency Bonus by character level (or CR).

Examples:
    python3 proficiency.py 5
    python3 proficiency.py 13
    python3 proficiency.py --table
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data" / "tables.json"


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("level", nargs="?", type=int, help="Character level or CR (1-20)")
    p.add_argument("--table", action="store_true", help="Show full PB table")
    p.add_argument("--json", action="store_true", help="Emit JSON")
    args = p.parse_args()

    with open(DATA, "r") as f:
        tables = json.load(f)

    pb = tables["proficiency_bonus"]

    if args.table:
        if args.json:
            print(json.dumps(pb, indent=2))
        else:
            print("Level | PB")
            print("------|----")
            for lvl in range(1, 21):
                print("  %2d  | +%d" % (lvl, pb[str(lvl)]))
        return 0

    if args.level is None:
        print("Provide a level or --table", file=sys.stderr)
        return 2

    if not (1 <= args.level <= 20):
        print("Level must be 1-20", file=sys.stderr)
        return 2

    bonus = pb[str(args.level)]
    if args.json:
        print(json.dumps({"level": args.level, "proficiency_bonus": bonus}))
    else:
        print("Level %d Proficiency Bonus: +%d" % (args.level, bonus))
    return 0


if __name__ == "__main__":
    sys.exit(main())
