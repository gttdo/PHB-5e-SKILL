---
name: phb-5e
description: Player's Handbook companion for D&D 5e (2024 edition). Use when the user wants to build, level up, or play a D&D character — picking class/species/background, generating ability scores, rolling dice, looking up spells/feats/conditions, planning multiclass builds, or interpreting player rules. Trigger phrases include "PHB", "player's handbook", "D&D character", "5e", "level up", "spell lookup", "feat", "subclass", "ability score", "roll dice", "what does X condition do".
---

# Player's Handbook 5e (2024 Edition)

This skill turns Claude into a Player's-Handbook companion for D&D 5e using the 2024 ruleset. It bundles procedural knowledge from the PHB 2024 (Basic Rules), lookup tables for classes/species/spells/feats/conditions, generator scripts, and character templates.

This skill complements the **DM 5e Skill** — that one runs sessions, this one builds and plays a character.

## When to use this skill

Invoke when the user wants to:
- **Create a character** — pick class, species, background, ability scores, equipment
- **Level up** — see new features, hit points, PB, spell slots
- **Look up a spell** — by name, level, school, class, casting time, concentration, ritual
- **Look up a feat or condition** — see exact mechanical effects
- **Plan a build** — multiclass prereqs, subclass picks, ASI vs feat trade-offs
- **Roll dice** — d20 with adv/dis, weapon damage, ability checks
- **Read the rules** — ability checks, saves, attacks, advantage, conditions, resting, death saves

## Repository layout

```
/SKILL.md                # This file
/SKILL-standalone.md     # Single-file variant with all critical tables inlined
/references/             # Paraphrased PHB 2024 rules by chapter
/scripts/                # Python utilities (no external deps)
/data/                   # JSON lookup tables
/templates/              # Markdown templates for character building
```

## Core procedural knowledge

Read the relevant reference file when you need detailed rules:

| Situation | Reference |
|---|---|
| Dice, abilities, D20 tests, advantage, actions, combat, damage, conditions overview | `references/chapter-01-playing-the-game.md` |
| 5-step character creation, advancement, multiclassing | `references/chapter-02-creating-a-character.md` |
| All 12 classes with level-1-to-20 features | `references/chapter-03-character-classes.md` |
| Backgrounds + species (lineages) | `references/chapter-04-character-origins.md` |
| Origin / General / Fighting Style / Epic Boon feats | `references/chapter-05-feats.md` |
| Coins, weapons (with mastery), armor, tools, gear | `references/chapter-06-equipment.md` |
| Spellcasting rules + spell list reference | `references/chapter-07-spells.md` |
| Conditions and authoritative term definitions | `references/rules-glossary.md` |

## Scripts

All scripts are Python 3, stdlib only, with `--help`. Run with `python3 scripts/<name>.py`.

| Script | Purpose | Example |
|---|---|---|
| `dice.py` | Roll dice notation (advantage/disadvantage) | `python3 scripts/dice.py "1d20+5" --adv` |
| `character_builder.py` | Generate ability scores + suggest classes | `python3 scripts/character_builder.py --method roll --suggest` |
| `level_up.py` | Show features/slots gained at a level | `python3 scripts/level_up.py --class Wizard --level 5` |
| `spell_lookup.py` | Search 339 spells by name/level/school/class | `python3 scripts/spell_lookup.py --class Bard --level 1` |
| `spell_slots.py` | Show spell slot progression | `python3 scripts/spell_slots.py --class Paladin --level 13` |
| `feat_lookup.py` | Browse feats by category or name | `python3 scripts/feat_lookup.py --category Origin` |
| `condition_lookup.py` | Show effects of any condition | `python3 scripts/condition_lookup.py paralyzed` |
| `proficiency.py` | Quick PB lookup by level | `python3 scripts/proficiency.py 13` |
| `ability_check.py` | Suggest skill for a described action | `python3 scripts/ability_check.py "I want to climb a wall" --modifier 5 --roll` |

## Data files (read directly if needed)

| File | Contains |
|---|---|
| `data/classes.json` | All 12 classes: HP/saves/skills/level features 1-20 |
| `data/species.json` | 9 species with size, speed, traits |
| `data/backgrounds.json` | 4 sample backgrounds (Acolyte, Criminal, Sage, Soldier) with ASIs/feat/skills |
| `data/feats.json` | Feats with category, prerequisite, summary |
| `data/spells.json` | 339 spells with level/school/classes/casting/range/components/duration |
| `data/conditions.json` | All 15 conditions with mechanical effects |
| `data/tables.json` | Ability mods, PB, XP, point-buy costs, slot tables, skills, sizes, cover, travel |

## Templates

Use these as scaffolds during character building / play:

| Template | Purpose |
|---|---|
| `templates/character_sheet.md` | Full character sheet |
| `templates/character_concept.md` | High-level concept brief (party role, themes, hooks) |
| `templates/spell_card.md` | A compact spell description card |
| `templates/level_up_log.md` | Per-level decisions log |
| `templates/subclass_brainstorm.md` | Compare 2-3 subclass options |

## Operating principles (apply every time you help build or run a character)

1. **Confirm the DM's table style** before recommending optional rules (multiclass, feats, flanking, etc.)
2. **Use the canonical DC table** (5/10/15/20/25/30) and **ability modifier** formula
3. **Adv and Disadv cancel completely** — they don't stack
4. **Add Proficiency Bonus** only when proficient with the skill, save, weapon, or tool
5. **Crit only on attack rolls** — natural 20 on a check or save is just a 20
6. **Bonus-action spell rule**: a leveled bonus-action spell limits your action that turn to a cantrip
7. **One Concentration at a time** — Con save when damaged at DC max(10, half damage)
8. **Background = ASIs + origin feat** in 2024; species does NOT grant ASIs
9. **Subclass at level 3** for all classes
10. **ASI levels = 4/8/12/16/19** (Fighter +6, +14; Rogue +10)

## Standard workflows

### Building a new character (Steps 1-5)

1. **Choose Class** — match primary ability to player concept
2. **Determine Origin** — Background (gives ASIs + origin feat), then Species (traits + size + speed)
3. **Determine Ability Scores** — confirm method with DM:
   - Roll: `python3 scripts/character_builder.py --method roll`
   - Standard array: `--method standard`
   - Point buy: assign manually using `data/tables.json:point_buy_cost`
4. **Choose Alignment** — pick from the 9 grid; this is roleplay, not mechanical
5. **Fill In Details** — class features (`scripts/level_up.py --class X --to Y`), equipment (Ch. 6), name, appearance

### Looking up a spell

```bash
# Find by name
python3 scripts/spell_lookup.py --name fireball -v

# All level-1 Cleric spells
python3 scripts/spell_lookup.py --class Cleric --level 1

# All concentration spells for the build
python3 scripts/spell_lookup.py --class Wizard --concentration

# All Evocation spells level 3
python3 scripts/spell_lookup.py --school Evocation --level 3
```

### Leveling up

```bash
# What do I get at level 5 Fighter?
python3 scripts/level_up.py --class Fighter --level 5

# Show every level from 1 to 11 for a Bard
python3 scripts/level_up.py --class Bard --to 11
```

Then use `templates/level_up_log.md` to record the decision.

### Looking up a condition

```bash
python3 scripts/condition_lookup.py paralyzed
python3 scripts/condition_lookup.py --list
```

### Adjudicating an improvised action

1. **Auto-success?** → describe; no roll
2. **Failure boring?** → no roll
3. **Yes, with stakes** → set DC from table (5/10/15/20/25/30)
4. **Use `scripts/ability_check.py`** to suggest the right skill

### Multiclass planning

1. Confirm the DM allows it
2. Check **prerequisites**: 13+ in primary ability of BOTH the current and new class
3. Use `data/classes.json` to compare features
4. Plot ASI levels carefully — a 1-level dip costs an ASI/feat opportunity

## What this skill does NOT do

- It does not replace the PHB — paraphrased rules; refer to the book for full text
- It does not include monster stat blocks (use Monster Manual / Appendix B)
- It does not include adventures, encounter math, or DM tools — those live in the **DM 5e Skill**
- It does not include all 16 backgrounds or all PHB feats — only those in the 2024 Basic Rules

## Quick lookup index

When asked for a number on the fly, prefer the script or table:

- **PB by level** → `data/tables.json:proficiency_bonus` or `scripts/proficiency.py`
- **Ability modifier** → `data/tables.json:ability_modifiers` (or compute floor((score-10)/2))
- **DC for a task** → `data/tables.json:typical_dcs`
- **XP threshold by level** → `data/tables.json:experience`
- **Spell slots** → `scripts/spell_slots.py`
- **Find a spell** → `scripts/spell_lookup.py`
- **Condition effects** → `scripts/condition_lookup.py`
- **Class HP / saves / features** → `data/classes.json`
