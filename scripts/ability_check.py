#!/usr/bin/env python3
"""Suggest the ability/skill for a described action and roll it.

Examples:
    python3 ability_check.py "I want to climb a wall"
    python3 ability_check.py "lie to the guard" --modifier 3 --roll
    python3 ability_check.py --list-skills
"""
from __future__ import annotations

import argparse
import json
import random
import sys
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data" / "tables.json"

# Heuristic keyword -> skill mapping
KEYWORDS = {
    "Athletics":      ["climb", "swim", "jump", "lift", "push", "pull", "break", "force", "shove"],
    "Acrobatics":     ["balance", "tumble", "flip", "dodge", "tightrope", "vault", "land"],
    "Sleight of Hand":["pickpocket", "palm", "conceal", "lift a", "filch", "pinch", "pluck"],
    "Stealth":        ["sneak", "hide", "shadow", "creep", "tail", "skulk"],
    "Arcana":         ["spell", "magic item", "rune", "wizardry", "arcane"],
    "History":        ["history", "ancient", "lore", "kingdom", "war story"],
    "Investigation":  ["search", "examine", "deduce", "clue", "investigate", "look for"],
    "Nature":         ["plant", "animal lore", "weather", "terrain"],
    "Religion":       ["god", "deity", "prayer", "ritual", "holy"],
    "Animal Handling":["calm an animal", "tame", "ride", "horse", "beast handle"],
    "Insight":        ["read", "intent", "lying", "motive", "feel"],
    "Medicine":       ["wound", "diagnose", "stabilize", "heal", "first aid"],
    "Perception":     ["notice", "spot", "hear", "see", "perceive"],
    "Survival":       ["track", "forage", "navigate", "wilderness", "hunt"],
    "Deception":      ["lie", "deceive", "trick", "bluff", "disguise"],
    "Intimidation":   ["threaten", "intimidate", "scare", "menace", "coerce"],
    "Performance":    ["perform", "sing", "dance", "act", "music", "entertain"],
    "Persuasion":     ["persuade", "convince", "negotiate", "diplomacy", "plea"],
}


def suggest(text):
    text_l = text.lower()
    matches = []
    for skill, keys in KEYWORDS.items():
        for k in keys:
            if k in text_l:
                matches.append(skill)
                break
    return matches


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("description", nargs="?", help="What is the character trying to do?")
    p.add_argument("--list-skills", action="store_true", help="List skills and abilities")
    p.add_argument("--modifier", type=int, default=0, help="Total modifier to add (ability + PB if proficient)")
    p.add_argument("--roll", action="store_true", help="Roll a d20 + modifier")
    p.add_argument("--seed", type=int, help="Seed for reproducible rolls")
    p.add_argument("--json", action="store_true", help="Emit JSON")
    args = p.parse_args()

    with open(DATA, "r") as f:
        tables = json.load(f)

    if args.list_skills:
        if args.json:
            print(json.dumps(tables["skills"], indent=2))
        else:
            print("Skills (and ability):")
            for skill, ab in sorted(tables["skills"].items()):
                print("  %-20s (%s)" % (skill, ab))
        return 0

    if not args.description:
        print("Provide an action description (or --list-skills)", file=sys.stderr)
        return 2

    if args.seed is not None:
        random.seed(args.seed)

    skills = suggest(args.description)
    out = {"description": args.description, "suggested_skills": skills}

    if not skills:
        out["note"] = "No clear skill match. DM picks the ability."

    if args.roll:
        d20 = random.randint(1, 20)
        out["roll"] = {"d20": d20, "modifier": args.modifier, "total": d20 + args.modifier}

    if args.json:
        print(json.dumps(out, indent=2))
    else:
        print("Action: %s" % args.description)
        if skills:
            print("Suggested skill(s):")
            for s in skills:
                ab = tables["skills"].get(s, "?")
                print("  %s (%s)" % (s, ab))
        else:
            print("No clear keyword match — DM picks the ability.")
        if args.roll:
            sign = "+" if args.modifier >= 0 else ""
            print("Roll: 1d20=%d %s%d = %d" % (out["roll"]["d20"], sign, args.modifier, out["roll"]["total"]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
