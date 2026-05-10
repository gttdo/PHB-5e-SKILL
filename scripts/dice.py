#!/usr/bin/env python3
"""Roll dice using D&D notation.

Examples:
    python3 dice.py "1d20+5"
    python3 dice.py "2d6+3"
    python3 dice.py "1d20+7" --adv
    python3 dice.py "1d20-2" --dis
    python3 dice.py "8d6"
    python3 dice.py "1d20+5" "2d8+3" "1d4"
"""
from __future__ import annotations

import argparse
import json
import random
import re
import sys

DICE_RE = re.compile(r"^\s*(\d*)d(\d+)\s*([+-]\s*\d+)?\s*$", re.IGNORECASE)


def roll_one(expr):
    m = DICE_RE.match(expr)
    if not m:
        raise ValueError("Invalid dice expression: %r" % expr)
    count = int(m.group(1) or "1")
    sides = int(m.group(2))
    mod_str = (m.group(3) or "").replace(" ", "")
    mod = int(mod_str) if mod_str else 0
    if count < 1 or count > 1000:
        raise ValueError("Dice count out of range: %d" % count)
    if sides < 2 or sides > 1000:
        raise ValueError("Die sides out of range: %d" % sides)
    rolls = [random.randint(1, sides) for _ in range(count)]
    return {"expr": expr, "rolls": rolls, "modifier": mod, "total": sum(rolls) + mod}


def roll_d20_advantage(modifier, kind="adv"):
    r1 = random.randint(1, 20)
    r2 = random.randint(1, 20)
    chosen = max(r1, r2) if kind == "adv" else min(r1, r2)
    sign = "+" if modifier >= 0 else ""
    return {
        "expr": "1d20%s%d (%s)" % (sign, modifier, kind),
        "rolls": [r1, r2],
        "chosen": chosen,
        "modifier": modifier,
        "total": chosen + modifier,
    }


def format_result(result):
    rolls_str = " + ".join(str(r) for r in result["rolls"])
    mod = result.get("modifier", 0)
    mod_part = (" %+d" % mod) if mod else ""
    if "chosen" in result:
        return "%-25s -> [%s] take %d%s = %d" % (
            result["expr"], rolls_str, result["chosen"], mod_part, result["total"]
        )
    return "%-25s -> [%s]%s = %d" % (result["expr"], rolls_str, mod_part, result["total"])


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("expressions", nargs="+", help="Dice expression(s) like '2d6+3'")
    p.add_argument("--adv", action="store_true", help="Roll 2d20 take higher (single 1d20 expr)")
    p.add_argument("--dis", action="store_true", help="Roll 2d20 take lower (single 1d20 expr)")
    p.add_argument("--json", action="store_true", help="Emit JSON")
    p.add_argument("--seed", type=int, help="Seed for reproducible rolls")
    args = p.parse_args()

    if args.seed is not None:
        random.seed(args.seed)

    if args.adv and args.dis:
        print("Error: --adv and --dis cancel; pass neither.", file=sys.stderr)
        return 2

    results = []
    for expr in args.expressions:
        if args.adv or args.dis:
            m = DICE_RE.match(expr)
            if not m or int(m.group(2)) != 20 or int(m.group(1) or 1) != 1:
                print("Error: --adv/--dis only valid with a single 1d20 expression.", file=sys.stderr)
                return 2
            mod_str = (m.group(3) or "").replace(" ", "")
            mod = int(mod_str) if mod_str else 0
            results.append(roll_d20_advantage(mod, "adv" if args.adv else "dis"))
        else:
            results.append(roll_one(expr))

    if args.json:
        print(json.dumps(results, indent=2))
    else:
        for r in results:
            print(format_result(r))
    return 0


if __name__ == "__main__":
    sys.exit(main())
