#!/usr/bin/env python3
"""Roll or assign starting ability scores and suggest a class fit.

Examples:
    python3 character_builder.py --method roll
    python3 character_builder.py --method standard
    python3 character_builder.py --method point-buy
    python3 character_builder.py --method roll --suggest --seed 42
"""
from __future__ import annotations

import argparse
import json
import random
import sys
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data"

ABILITIES = ["Strength", "Dexterity", "Constitution", "Intelligence", "Wisdom", "Charisma"]
STANDARD_ARRAY = [15, 14, 13, 12, 10, 8]


def load(name):
    with open(DATA / name, "r") as f:
        return json.load(f)


def roll_4d6_drop_lowest():
    rolls = sorted([random.randint(1, 6) for _ in range(4)])
    return sum(rolls[1:])


def roll_array():
    return [roll_4d6_drop_lowest() for _ in range(6)]


def ability_modifier(score):
    return (score - 10) // 2


def suggest_class(scores, classes):
    """Score each class by sum of its primary ability scores."""
    suggestions = []
    for name, info in classes.items():
        best = sum(scores[a] for a in info["primary_ability"])
        suggestions.append((name, best, info["primary_ability"], info["complexity"]))
    suggestions.sort(key=lambda x: -x[1])
    return suggestions


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--method", choices=["roll", "standard", "point-buy"], default="roll",
                   help="How to generate scores")
    p.add_argument("--scores", nargs=6, type=int, metavar="SCORE",
                   help="6 scores to assign (Str Dex Con Int Wis Cha) — overrides --method")
    p.add_argument("--suggest", action="store_true", help="Suggest classes based on scores")
    p.add_argument("--seed", type=int, help="Seed for reproducible rolls")
    p.add_argument("--json", action="store_true", help="Emit JSON")
    args = p.parse_args()

    if args.seed is not None:
        random.seed(args.seed)

    if args.scores:
        raw = args.scores
        method = "manual"
    elif args.method == "standard":
        raw = list(STANDARD_ARRAY)
        method = "standard array"
    elif args.method == "point-buy":
        raw = [13, 13, 13, 12, 12, 11]  # Sample baseline ~27 pts
        method = "point-buy (sample)"
    else:
        raw = roll_array()
        method = "rolled (4d6 drop lowest)"

    scores = dict(zip(ABILITIES, raw))
    mods = {a: ability_modifier(s) for a, s in scores.items()}

    output = {
        "method": method,
        "raw": raw,
        "scores": scores,
        "modifiers": mods,
    }

    if args.suggest:
        classes = load("classes.json")
        suggestions = suggest_class(scores, classes)
        output["class_suggestions"] = [
            {"class": n, "primary_total": t, "primary": a, "complexity": c}
            for n, t, a, c in suggestions[:5]
        ]

    if args.json:
        print(json.dumps(output, indent=2))
    else:
        print("Method: %s" % method)
        print("Scores (unassigned): %s" % raw)
        print()
        print("%-15s %5s  %4s" % ("Ability", "Score", "Mod"))
        print("-" * 30)
        for a in ABILITIES:
            sign = "+" if mods[a] >= 0 else ""
            print("%-15s %5d  %s%d" % (a, scores[a], sign, mods[a]))
        if args.suggest and "class_suggestions" in output:
            print()
            print("Top class fits (by primary ability total):")
            for c in output["class_suggestions"]:
                print("  %-12s primary=%s  total=%d  complexity=%s" % (
                    c["class"], "/".join(c["primary"]), c["primary_total"], c["complexity"]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
