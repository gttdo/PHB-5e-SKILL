#!/usr/bin/env python3
"""Show spell slots per spell level for a caster class at a given character level.

Examples:
    python3 spell_slots.py --class Wizard --level 5
    python3 spell_slots.py --class Paladin --level 13
    python3 spell_slots.py --class Warlock --level 11
    python3 spell_slots.py --table  # Print full progression for all caster types
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data"


def load(name):
    with open(DATA / name, "r") as f:
        return json.load(f)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--class", dest="cls", help="Class name")
    p.add_argument("--level", type=int, help="Character level (1-20)")
    p.add_argument("--table", action="store_true", help="Print full progression table")
    p.add_argument("--json", action="store_true", help="Emit JSON")
    args = p.parse_args()

    classes = load("classes.json")
    tables = load("tables.json")

    if args.table:
        if args.json:
            print(json.dumps({
                "full_caster": tables["full_caster_slots"],
                "half_caster": tables["half_caster_slots"],
                "warlock": tables["warlock_slots"],
            }, indent=2))
        else:
            print("Full Caster (Bard/Cleric/Druid/Sorcerer/Wizard)")
            print("Lvl | %s" % " ".join(["%-3s" % ("L%d"%i) for i in range(1,10)]))
            for lvl in range(1, 21):
                slots = tables["full_caster_slots"][str(lvl)]
                print("%3d | %s" % (lvl, " ".join(["%-3s" % (s if s else "-") for s in slots])))
            print()
            print("Half Caster (Paladin/Ranger)")
            print("Lvl | %s" % " ".join(["%-3s" % ("L%d"%i) for i in range(1,6)]))
            for lvl in range(1, 21):
                slots = tables["half_caster_slots"][str(lvl)]
                print("%3d | %s" % (lvl, " ".join(["%-3s" % (s if s else "-") for s in slots])))
            print()
            print("Warlock (Pact Magic)")
            for lvl in range(1, 21):
                w = tables["warlock_slots"][str(lvl)]
                print("Lvl %2d: %d slots at level %d" % (lvl, w["slots"], w["level"]))
        return 0

    if not args.cls or not args.level:
        print("Provide --class and --level (or --table)", file=sys.stderr)
        return 2

    if args.cls not in classes:
        print("Unknown class: %s" % args.cls, file=sys.stderr)
        return 2

    caster = classes[args.cls]["caster"]
    if caster == "none":
        print("%s is not a spellcaster." % args.cls)
        return 0

    if caster == "full":
        slots = tables["full_caster_slots"][str(args.level)]
    elif caster == "half":
        slots = tables["half_caster_slots"][str(args.level)]
    else:
        slots = tables["warlock_slots"][str(args.level)]

    if args.json:
        print(json.dumps({"class": args.cls, "level": args.level, "caster": caster, "slots": slots}))
    else:
        print("%s, level %d (%s caster)" % (args.cls, args.level, caster))
        if caster == "pact":
            print("  Pact Magic: %d slots at level %d (recharge on Short Rest)" % (slots["slots"], slots["level"]))
        else:
            for i, n in enumerate(slots, 1):
                if n:
                    print("  L%d: %d slot%s" % (i, n, "s" if n != 1 else ""))
            if not any(slots):
                print("  (no slots yet)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
