#!/usr/bin/env python3
"""Show what a character gains when leveling up.

Examples:
    python3 level_up.py --class Fighter --level 5
    python3 level_up.py --class Wizard --from 4 --to 5
    python3 level_up.py --class Bard --to 11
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


def slots_for(caster_type, level, tables):
    if caster_type == "full":
        return tables["full_caster_slots"].get(str(level))
    if caster_type == "half":
        return tables["half_caster_slots"].get(str(level))
    if caster_type == "pact":
        info = tables["warlock_slots"].get(str(level))
        if not info:
            return None
        return [info["slots"], info["level"]]
    return None


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--class", dest="cls", required=True, help="Class name")
    p.add_argument("--level", type=int, help="Show features gained at this level only")
    p.add_argument("--from", dest="from_lvl", type=int, default=1, help="Start level (with --to)")
    p.add_argument("--to", dest="to_lvl", type=int, help="End level (shows summary 1..to)")
    p.add_argument("--json", action="store_true", help="Emit JSON")
    args = p.parse_args()

    classes = load("classes.json")
    tables = load("tables.json")

    if args.cls not in classes:
        print("Unknown class: %s. Pick one of: %s" % (args.cls, ", ".join(classes.keys())),
              file=sys.stderr)
        return 2
    cls = classes[args.cls]

    if args.level:
        levels = [args.level]
    elif args.to_lvl:
        levels = list(range(args.from_lvl, args.to_lvl + 1))
    else:
        levels = [1]

    output = {"class": args.cls, "caster": cls["caster"], "levels": []}

    for lvl in levels:
        feats = cls["level_features"].get(str(lvl), [])
        pb = tables["proficiency_bonus"].get(str(lvl))
        slots = slots_for(cls["caster"], lvl, tables)
        entry = {
            "level": lvl,
            "proficiency_bonus": pb,
            "features": feats,
            "spell_slots": slots,
        }
        output["levels"].append(entry)

    if args.json:
        print(json.dumps(output, indent=2))
    else:
        print("Class: %s  (%s caster)" % (args.cls, cls["caster"]))
        print("Hit Die: d%d   Saves: %s" % (cls["hit_die"], ", ".join(cls["saves"])))
        print()
        for entry in output["levels"]:
            print("Level %d   PB +%d" % (entry["level"], entry["proficiency_bonus"]))
            if entry["features"]:
                for f in entry["features"]:
                    print("  - %s" % f)
            else:
                print("  (no class features)")
            if entry["spell_slots"]:
                if cls["caster"] == "pact":
                    print("  Spell Slots: %d slots at level %d" % (entry["spell_slots"][0], entry["spell_slots"][1]))
                else:
                    parts = []
                    for i, n in enumerate(entry["spell_slots"], start=1):
                        if n:
                            parts.append("L%d:%d" % (i, n))
                    if parts:
                        print("  Spell Slots: %s" % ", ".join(parts))
            print()
    return 0


if __name__ == "__main__":
    sys.exit(main())
