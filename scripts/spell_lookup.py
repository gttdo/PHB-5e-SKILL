#!/usr/bin/env python3
"""Search and filter D&D 2024 spells.

Examples:
    python3 spell_lookup.py --name fireball
    python3 spell_lookup.py --class Wizard --level 1
    python3 spell_lookup.py --school Evocation --level 3
    python3 spell_lookup.py --concentration --class Bard
    python3 spell_lookup.py --ritual
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data" / "spells.json"

CLASSES = ["Bard", "Cleric", "Druid", "Paladin", "Ranger", "Sorcerer", "Warlock", "Wizard"]
SCHOOLS = ["Abjuration", "Conjuration", "Divination", "Enchantment",
           "Evocation", "Illusion", "Necromancy", "Transmutation"]


def load_spells():
    if not DATA.exists():
        print("Error: %s not found." % DATA, file=sys.stderr)
        sys.exit(1)
    with open(DATA, "r") as f:
        return json.load(f)


def matches(spell, args):
    if args.name and args.name.lower() not in spell["name"].lower():
        return False
    if args.level is not None and spell.get("level") != args.level:
        return False
    if args.cls and args.cls not in (spell.get("classes") or []):
        return False
    if args.school and (spell.get("school") or "").lower() != args.school.lower():
        return False
    if args.concentration:
        dur = (spell.get("duration") or "").lower()
        if "concentration" not in dur:
            return False
    if args.ritual:
        ct = (spell.get("casting_time") or "").lower()
        if "ritual" not in ct:
            return False
    return True


def format_spell(s, verbose=False):
    lvl = "Cantrip" if s.get("level") == 0 else "L%s" % s.get("level")
    classes = ", ".join(s.get("classes") or [])
    out = "%-30s  [%s %s]  %s" % (s["name"], lvl, s.get("school") or "?", classes)
    if verbose:
        out += "\n  Casting: %s | Range: %s | Components: %s | Duration: %s" % (
            s.get("casting_time") or "?",
            s.get("range") or "?",
            s.get("components") or "?",
            s.get("duration") or "?",
        )
    return out


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--name", help="Filter by name fragment (case-insensitive)")
    p.add_argument("--level", type=int, choices=range(0, 10),
                   help="Filter by spell level (0-9)")
    p.add_argument("--class", dest="cls", choices=CLASSES, help="Filter by spellcasting class")
    p.add_argument("--school", choices=SCHOOLS + [s.lower() for s in SCHOOLS], help="Filter by school")
    p.add_argument("--concentration", action="store_true", help="Concentration spells only")
    p.add_argument("--ritual", action="store_true", help="Ritual spells only")
    p.add_argument("--verbose", "-v", action="store_true", help="Show casting time, range, etc.")
    p.add_argument("--json", action="store_true", help="Emit JSON output")
    p.add_argument("--limit", type=int, default=200, help="Max results to display")
    args = p.parse_args()

    spells = load_spells()
    results = [s for s in spells if matches(s, args)]
    results.sort(key=lambda s: (s.get("level") or 0, s["name"]))

    if args.json:
        print(json.dumps(results[: args.limit], indent=2))
        return 0

    if not results:
        print("No spells found.")
        return 0

    print("Found %d spell(s)" % len(results))
    for s in results[: args.limit]:
        print(format_spell(s, verbose=args.verbose))
    if len(results) > args.limit:
        print("... %d more (use --limit)" % (len(results) - args.limit))
    return 0


if __name__ == "__main__":
    sys.exit(main())
