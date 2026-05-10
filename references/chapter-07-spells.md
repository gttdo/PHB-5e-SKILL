# Chapter 7: Spells — Player Reference

Source: PHB 2024 Ch. 7 / 2024 Basic Rules. Spellcasting rules and spell descriptions. The full machine-readable spell list lives in `data/spells.json` (339 spells).

> Use `python3 scripts/spell_lookup.py` to query spells by name, level, school, or class.

## Gaining Spells

Before you can cast a spell, you must have it **prepared** in your mind or have access via a magic item. Class features specify which spells you have access to.

### Preparing Spells

You change your prepared list according to your class:

| Class | Change When... | Number of Spells Changeable |
|---|---|---|
| Bard | Gain a level | One |
| Cleric | Finish a Long Rest | Any |
| Druid | Finish a Long Rest | Any |
| Paladin | Finish a Long Rest | One |
| Ranger | Finish a Long Rest | One |
| Sorcerer | Gain a level | One |
| Warlock | Gain a level | One |
| Wizard | Finish a Long Rest | Any |

### Always-Prepared Spells
Some features grant spells that are always prepared and don't count against your limit (e.g., domain spells, racial spells).

## Casting Spells

### Spell Levels (0–9)
- **Cantrips (level 0)** — castable at-will, no slot needed
- **Levels 1–9** — require a spell slot

### Spell Slots
- **Limited per long rest** (Warlock: per short rest)
- A spell consumes a slot **of its level or higher**
- Higher slot can boost the spell (see "Using a Higher-Level Spell Slot" in each spell)
- All expended slots restored on **Long Rest**

### Casting Without Slots
- Cantrips
- Rituals (with the **Ritual** tag, +10 minutes casting)
- Features that let you cast at-will or X/day

### Schools of Magic

| School | Typical Effects |
|---|---|
| Abjuration | Prevents or reverses harmful effects |
| Conjuration | Transports creatures or objects |
| Divination | Reveals information |
| Enchantment | Influences minds |
| Evocation | Channels destructive energy |
| Illusion | Deceives the mind or senses |
| Necromancy | Manipulates life and death |
| Transmutation | Transforms creatures or objects |

## Spell Components

| Code | Component | Notes |
|---|---|---|
| V | Verbal | Spoken words; can't cast if gagged or in magical silence |
| S | Somatic | Hand gestures; need a free hand (a spellcasting focus or component pouch counts) |
| M | Material | Specific item (consumed if marked) — Component Pouch or Focus substitutes for items without listed cost |

## Casting Time

- **Action** — most common
- **Bonus Action** — quick spells (only one slot-spell per turn rule applies)
- **Reaction** — triggered (Counterspell, Shield)
- **Ritual** — +10 minutes; doesn't expend a slot, only on the Ritual tag
- **1 minute / 10 minutes / 1 hour** — long-form castings (often utility/ritual)

### One Spell with a Spell Slot per Turn
You can cast only ONE leveled spell using a spell slot per turn (cantrips don't count). Bonus-action spells limit your other action's spell to a cantrip.

## Range
- **Self / Touch** — caster only or contact
- **Specific feet** (e.g., 30 ft, 60 ft, 120 ft)
- **Sight** — anywhere you can see

## Duration
- **Instantaneous** — effect resolves at cast
- **Concentration** — you maintain the effect; lose on damage (Con save DC 10 or half damage; whichever higher), Incapacitated, or casting another Concentration spell
- **Specific time** (1 round, 1 minute, 1 hour, 8 hours, 24 hours, etc.)

## Effects

### Targets
A spell describes who/what it can target. **You can't target what you can't see** unless the spell says otherwise.

### Saving Throws
Save DC = **8 + Spellcasting ability mod + PB**. Half-damage on success unless spell says otherwise.

### Spell Attacks
Attack bonus = **Spellcasting ability mod + PB**. Roll d20, compare to AC. Crit on natural 20.

### Combining Spell Effects
The most potent effect of overlapping spells applies. Same-effect spells **don't stack**.

## Spell List (339 spells in 2024 Basic Rules)

The complete spell list is stored as structured data in `data/spells.json`. Each entry contains:
- `name` — spell name
- `level` — 0 (cantrip) through 9
- `school` — one of the 8 schools
- `classes` — array of classes that have access
- `casting_time` — Action / Bonus Action / Reaction / X minutes / Ritual
- `range` — Self / Touch / X feet / Sight
- `components` — V, S, M (material details stripped from data; see source for specifics)
- `duration` — Instantaneous / X rounds/minutes/hours / Concentration

Use `scripts/spell_lookup.py` for queries:

```bash
# All level-1 Wizard spells
python3 scripts/spell_lookup.py --class Wizard --level 1

# All Cleric cantrips
python3 scripts/spell_lookup.py --class Cleric --level 0

# Search by name fragment
python3 scripts/spell_lookup.py --name fireball

# All concentration spells
python3 scripts/spell_lookup.py --concentration

# All Evocation spells
python3 scripts/spell_lookup.py --school Evocation
```

## Player Agent Implications

1. **Prepared spells matter** — you can only cast what you prepared (with the listed exception: Wizards can ritual-cast unprepared spells from their book)
2. **Concentration is a slot** — you can only maintain one Concentration effect at a time
3. **Bonus-action spell rule**: if you cast a leveled spell as a bonus action, your action that turn can only be a cantrip
4. **Cantrips scale** at character level (not class) — 1, 5, 11, 17 are scaling tiers
5. **Spell save DC and attack bonus** = 8 + (PB + spellcasting mod) and (PB + spellcasting mod)
6. **Ritual casting** = +10 minutes, no slot — great for Alarm, Detect Magic, Identify
7. **Use higher slots** to amplify lower-level spells (extra dice, extra targets)
8. **Material components with cost** are NOT replaceable by a focus
