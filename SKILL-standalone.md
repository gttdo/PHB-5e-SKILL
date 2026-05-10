---
name: phb-5e
description: Player's Handbook companion for D&D 5e (2024 edition). Use when the user wants to build, level up, or play a D&D character — picking class/species/background, generating ability scores, rolling dice, looking up spells/feats/conditions, planning multiclass builds, or interpreting player rules. Trigger phrases include "PHB", "player's handbook", "D&D character", "5e", "level up", "spell lookup", "feat", "subclass", "ability score", "roll dice", "what does X condition do".
---

# Player's Handbook 5e (2024 Edition) — Standalone

Self-contained Player skill for D&D 5e (2024). All critical mechanics, ability/skill/feat/spell-slot tables, class summaries, species traits, conditions, and equipment are inlined — no external files required.

## When to use this skill

Invoke when the user wants to:
- **Create a character** — pick class, species, background, ability scores, equipment
- **Level up** — see new features, hit points, PB, spell slots
- **Look up a spell, feat, or condition**
- **Plan a build** — multiclass prereqs, subclass picks, ASI vs feat trade-offs
- **Roll dice** — d20 with adv/dis, weapon damage, ability checks
- **Read the rules** — checks, saves, attacks, advantage, conditions, resting, death saves

## Operating principles (apply every time)

1. **Confirm the DM's table style** before recommending optional rules
2. **Use the canonical DC table** (5/10/15/20/25/30) and ability modifier formula
3. **Adv and Disadv cancel completely** — no stacking
4. **Add Proficiency Bonus** only when proficient (skill, save, weapon, tool)
5. **Crit only on attack rolls** — natural 20 on a check or save is just a 20
6. **Bonus-action spell rule**: a leveled bonus-action spell limits your action that turn to a cantrip
7. **One Concentration at a time** — Con save when damaged at DC max(10, half damage)
8. **Background = ASIs + origin feat** in 2024; species does NOT grant ASIs
9. **Subclass at level 3** for all classes
10. **ASI levels = 4/8/12/16/19** (Fighter +6, +14; Rogue +10)

# CORE TABLES (inlined)

## Ability Modifiers

| Score | Mod | Score | Mod |
|---|---|---|---|
| 1 | −5 | 16–17 | +3 |
| 2–3 | −4 | 18–19 | +4 |
| 4–5 | −3 | 20–21 | +5 |
| 6–7 | −2 | 22–23 | +6 |
| 8–9 | −1 | 24–25 | +7 |
| 10–11 | +0 | 26–27 | +8 |
| 12–13 | +1 | 28–29 | +9 |
| 14–15 | +2 | 30 | +10 |

Formula: `mod = floor((score − 10) / 2)`.

## Proficiency Bonus by Level

| Level | PB | Level | PB |
|---|---|---|---|
| 1–4 | +2 | 13–16 | +5 |
| 5–8 | +3 | 17–20 | +6 |
| 9–12 | +4 | 21+ | +7 to +9 |

## Difficulty Class

| Difficulty | DC |
|---|---|
| Very easy | 5 |
| Easy | 10 |
| Medium | 15 |
| Hard | 20 |
| Very hard | 25 |
| Nearly impossible | 30 |

## Skills (18)

| Skill | Ability |
|---|---|
| Acrobatics | Dex |
| Animal Handling | Wis |
| Arcana | Int |
| Athletics | Str |
| Deception | Cha |
| History | Int |
| Insight | Wis |
| Intimidation | Cha |
| Investigation | Int |
| Medicine | Wis |
| Nature | Int |
| Perception | Wis |
| Performance | Cha |
| Persuasion | Cha |
| Religion | Int |
| Sleight of Hand | Dex |
| Stealth | Dex |
| Survival | Wis |

## Combat Actions

| Action | Effect |
|---|---|
| Attack | Attack with weapon or Unarmed Strike |
| Dash | Extra movement = Speed |
| Disengage | Movement doesn't provoke OAs |
| Dodge | Atk vs you Disadv; Dex saves Adv |
| Help | Aid an ally's check or attack |
| Hide | Dex (Stealth) check |
| Influence | Cha or Wis check to alter attitude |
| Magic | Cast spell, use magic item |
| Ready | Triggered action |
| Search | Wis check |
| Study | Int check |
| Utilize | Use a nonmagical object |

## Conditions (15)

| Condition | Key Effects |
|---|---|
| Blinded | Auto-fail sight checks; you Disadv attack, attackers Adv |
| Charmed | Can't attack charmer; charmer has Adv on social checks |
| Deafened | Auto-fail hearing checks |
| Exhaustion | Stacks 1–6 (die at 6); −2/level on D20 Tests; −5 ft Speed/level; Long Rest -1 |
| Frightened | Disadv on checks/atk while source in sight; can't move closer |
| Grappled | Speed 0; Disadv atk vs others |
| Incapacitated | No Action/Bonus/Reaction; Concentration broken; Disadv Initiative |
| Invisible | Adv Initiative; Disadv vs you, Adv your atk; Heavily Obscured |
| Paralyzed | Incapacitated, Speed 0, auto-fail Str/Dex saves, atks Adv, auto-Crit within 5 ft |
| Petrified | Incapacitated, Speed 0, atk Adv, Resistance all dmg, immune Poison/disease |
| Poisoned | Disadv on attack rolls and ability checks |
| Prone | Crawl-only or half-Speed to stand; Disadv your atks; melee atks Adv vs you, ranged Disadv |
| Restrained | Speed 0, Disadv atks, atks Adv vs you, Disadv Dex saves |
| Stunned | Incapacitated, auto-fail Str/Dex saves, atk Adv |
| Unconscious | Incapacitated + Prone, Speed 0, auto-fail Str/Dex saves, auto-Crit within 5 ft |

## Death Saves

At 0 HP, start of turn: roll d20.
- 10+ = success; 1–9 = failure
- 3 successes = Stable; 3 failures = dead
- Natural 20 = regain 1 HP
- Natural 1 = 2 failures
- Damage at 0 HP = automatic failure (2 if Crit; instant death if damage ≥ HP max)

# CHARACTER CREATION (5 STEPS)

1. **Choose Class** (12 options below)
2. **Determine Origin** — background (gives ASIs +3, origin feat, 2 skills, 1 tool) + species (size/speed/traits)
3. **Determine Ability Scores** — roll 4d6 drop lowest, standard array (15/14/13/12/10/8), or 27-pt buy
4. **Choose Alignment** — 9-option grid (Lawful/Neutral/Chaotic × Good/Neutral/Evil)
5. **Fill In Details** — features, equipment, name, appearance

## Point-Buy Costs

| Score | Cost |
|---|---|
| 8 | 0 |
| 9 | 1 |
| 10 | 2 |
| 11 | 3 |
| 12 | 4 |
| 13 | 5 |
| 14 | 7 |
| 15 | 9 |

(Max 15 before background ASIs; 27-point budget total.)

## Character Advancement

| Level | XP | PB |
|---|---|---|
| 1 | 0 | +2 |
| 2 | 300 | +2 |
| 3 | 900 | +2 |
| 4 | 2,700 | +2 |
| 5 | 6,500 | +3 |
| 6 | 14,000 | +3 |
| 7 | 23,000 | +3 |
| 8 | 34,000 | +3 |
| 9 | 48,000 | +4 |
| 10 | 64,000 | +4 |
| 11 | 85,000 | +4 |
| 12 | 100,000 | +4 |
| 13 | 120,000 | +5 |
| 14 | 140,000 | +5 |
| 15 | 165,000 | +5 |
| 16 | 195,000 | +5 |
| 17 | 225,000 | +6 |
| 18 | 265,000 | +6 |
| 19 | 305,000 | +6 |
| 20 | 355,000 | +6 |

# CLASSES (12)

| Class | Primary | HD | Saves | Caster | Complexity |
|---|---|---|---|---|---|
| Barbarian | Str | d12 | Str, Con | none | Average |
| Bard | Cha | d8 | Dex, Cha | full | High |
| Cleric | Wis | d8 | Wis, Cha | full | Average |
| Druid | Wis | d8 | Int, Wis | full | High |
| Fighter | Str or Dex | d10 | Str, Con | none | Low |
| Monk | Dex+Wis | d8 | Str, Dex | none | High |
| Paladin | Str+Cha | d10 | Wis, Cha | half | Average |
| Ranger | Dex+Wis | d10 | Str, Dex | half | Average |
| Rogue | Dex | d8 | Dex, Int | none | Low |
| Sorcerer | Cha | d6 | Con, Cha | full | High |
| Warlock | Cha | d8 | Wis, Cha | pact | High |
| Wizard | Int | d6 | Int, Wis | full | Average |

All 12 choose **Subclass at Level 3**. ASIs at 4/8/12/16/19 (Fighter +6,+14; Rogue +10). Epic Boon at 19; capstone at 20.

## Spell Slots — Full Caster

| Lvl | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 2 | — | — | — | — | — | — | — | — |
| 2 | 3 | — | — | — | — | — | — | — | — |
| 3 | 4 | 2 | — | — | — | — | — | — | — |
| 4 | 4 | 3 | — | — | — | — | — | — | — |
| 5 | 4 | 3 | 2 | — | — | — | — | — | — |
| 6 | 4 | 3 | 3 | — | — | — | — | — | — |
| 7 | 4 | 3 | 3 | 1 | — | — | — | — | — |
| 8 | 4 | 3 | 3 | 2 | — | — | — | — | — |
| 9 | 4 | 3 | 3 | 3 | 1 | — | — | — | — |
| 10 | 4 | 3 | 3 | 3 | 2 | — | — | — | — |
| 11 | 4 | 3 | 3 | 3 | 2 | 1 | — | — | — |
| 13 | 4 | 3 | 3 | 3 | 2 | 1 | 1 | — | — |
| 15 | 4 | 3 | 3 | 3 | 2 | 1 | 1 | 1 | — |
| 17 | 4 | 3 | 3 | 3 | 2 | 1 | 1 | 1 | 1 |
| 20 | 4 | 3 | 3 | 3 | 3 | 2 | 2 | 1 | 1 |

## Half Caster (Paladin, Ranger)

| Lvl | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| 2 | 2 | — | — | — | — |
| 5 | 4 | 2 | — | — | — |
| 9 | 4 | 3 | 2 | — | — |
| 13 | 4 | 3 | 3 | 1 | — |
| 17 | 4 | 3 | 3 | 3 | 1 |
| 20 | 4 | 3 | 3 | 3 | 2 |

## Warlock (Pact Magic — short-rest slots)

| Lvl | Slots | Slot Lvl |
|---|---|---|
| 1 | 1 | 1 |
| 3 | 2 | 2 |
| 5 | 2 | 3 |
| 7 | 2 | 4 |
| 9–10 | 2 | 5 |
| 11–16 | 3 | 5 |
| 17–20 | 4 | 5 |

Plus **Mystic Arcanum** at 11/13/15/17 (one each of L6/L7/L8/L9 spell, 1/long rest).

# SPECIES (9 — 2024 Basic Rules)

| Species | Size | Speed | Key Traits |
|---|---|---|---|
| Dragonborn | M | 30 | Draconic Ancestry, Breath Weapon (15-ft Cone or 30-ft Line), Dmg Resistance, Darkvision 60, Draconic Flight (lvl 5) |
| Dwarf | M | 30 | Darkvision 120, Dwarven Resilience (Adv vs Poisoned, Resist poison), Dwarven Toughness (+1 HP/level), Stonecunning |
| Elf | M | 30 | Darkvision 60, Elven Lineage (Drow/High/Wood), Fey Ancestry, Keen Senses (Perception), Trance |
| Gnome | S | 30 | Darkvision 60, Gnomish Cunning (Adv Int/Wis/Cha saves), Lineage (Forest/Rock) |
| Goliath | M | 35 | Giant Ancestry, Large Form (lvl 5), Powerful Build |
| Halfling | S | 30 | Brave (vs Frightened), Halfling Nimbleness, Luck (reroll 1s), Naturally Stealthy |
| Human | M | 30 | Resourceful (Heroic Inspiration after long rest), Skillful (1 skill), Versatile (1 origin feat) |
| Orc | M | 30 | Adrenaline Rush (Dash + temp HP), Darkvision 120, Relentless Endurance |
| Tiefling | M | 30 | Darkvision 60, Fiendish Legacy (Abyssal/Chthonic/Infernal), Otherworldly Presence (Thaumaturgy) |

# BACKGROUNDS (4 sample — full PHB has 16)

| Background | ASIs | Feat | Skills | Tool |
|---|---|---|---|---|
| Acolyte | Int, Wis, Cha | Magic Initiate (Cleric) | Insight, Religion | Calligrapher's Supplies |
| Criminal | Dex, Con, Int | Alert | Sleight of Hand, Stealth | Thieves' Tools |
| Sage | Con, Int, Wis | Magic Initiate (Wizard) | Arcana, History | Calligrapher's Supplies |
| Soldier | Str, Dex, Con | Savage Attacker | Athletics, Intimidation | One Gaming Set |

# FEATS (Basic Rules subset)

## Origin (taken via background)
- **Alert** — +PB to Initiative; swap Initiative with ally
- **Magic Initiate*** — 2 cantrips + 1 L1 spell (Cleric/Druid/Wizard)
- **Savage Attacker** — Once/turn reroll weapon damage dice
- **Skilled*** — Gain proficiency in 3 skills or tools

## General
- **ASI*** — +2 one ability or +1/+1 (max 20)
- **Grappler** — +1 Str/Dex; punch+grab; Adv vs grappled

## Fighting Style (require class feature)
- **Archery** — +2 ranged attacks
- **Defense** — +1 AC in armor
- **Great Weapon Fighting** — Reroll 1s and 2s on 2H melee damage
- **Two-Weapon Fighting** — Add ability mod to off-hand bonus attack damage

## Epic Boons (lvl 19+, all give +1 ability max 30)
- **Combat Prowess** — Once/turn: missed attack hits
- **Dimensional Travel** — Teleport 30 ft after Attack/Magic action
- **Fate** — ±2d4 on D20 Test within 60 ft
- **Irresistible Offense** — Weapon attacks ignore Resistance
- **Night Spirit** — Stealth/Resist benefits in dim light or darkness
- **Spell Recall** — Recover slot 1/long rest
- **Truesight** — 60 ft

*Repeatable*

# EQUIPMENT (highlights)

## Coins

| Coin | Value (GP) |
|---|---|
| CP | 1/100 |
| SP | 1/10 |
| EP | 1/2 |
| GP | 1 |
| PP | 10 |

## Weapon Mastery Properties

| Mastery | Effect |
|---|---|
| Cleave | Hit a 2nd target within 5 ft (1/turn) |
| Graze | On miss: deal ability-mod damage |
| Nick | Light bonus attack as part of Attack action (1/turn) |
| Push | On hit: push 10 ft if Large or smaller |
| Sap | Target has Disadv on its next attack |
| Slow | −10 ft to target's Speed |
| Topple | Con save vs Prone |
| Vex | Adv on next attack vs target |

## Sample Weapons

| Weapon | Damage | Properties | Mastery |
|---|---|---|---|
| Dagger | 1d4 P | Finesse, Light, Thrown 20/60 | Nick |
| Shortsword | 1d6 P | Finesse, Light | Vex |
| Longsword | 1d8 S | Versatile (1d10) | Sap |
| Greatsword | 2d6 S | Heavy, Two-Handed | Graze |
| Greataxe | 1d12 S | Heavy, Two-Handed | Cleave |
| Rapier | 1d8 P | Finesse | Vex |
| Quarterstaff | 1d6 B | Versatile (1d8) | Topple |
| Shortbow | 1d6 P | Ammo 80/320, Two-Handed | Vex |
| Longbow | 1d8 P | Ammo 150/600, Heavy, Two-Handed | Slow |
| Crossbow, Light | 1d8 P | Ammo 80/320, Loading, Two-Handed | Slow |

## Armor (highlights)

| Armor | Type | AC | Stealth |
|---|---|---|---|
| Leather | Light | 11 + Dex | — |
| Studded Leather | Light | 12 + Dex | — |
| Chain Shirt | Medium | 13 + Dex (max 2) | — |
| Half Plate | Medium | 15 + Dex (max 2) | Disadv |
| Chain Mail (Str 13) | Heavy | 16 | Disadv |
| Plate (Str 15) | Heavy | 18 | Disadv |
| Shield | Shield | +2 | — |

# SPELLCASTING (rules)

- **Spell Save DC** = 8 + spellcasting mod + PB
- **Spell Attack** = spellcasting mod + PB
- **One leveled spell per turn** with a slot (cantrips don't count)
- **Concentration** — only one at a time; Con save when damaged at DC max(10, half damage)
- **Ritual** — +10 minutes; no slot
- **Components**: V (verbal), S (somatic), M (material — focus or pouch substitutes if no listed cost)
- **Spell Schools**: Abjuration, Conjuration, Divination, Enchantment, Evocation, Illusion, Necromancy, Transmutation

# DAMAGE TYPES

Acid · Bludgeoning · Cold · Fire · Force · Lightning · Necrotic · Piercing · Poison · Psychic · Radiant · Slashing · Thunder

# COVER

| Degree | AC/Save Bonus |
|---|---|
| Half | +2 |
| Three-Quarters | +5 |
| Total | Untargetable |

# REST RULES

- **Short Rest** — 1 hour; spend Hit Dice (each = 1 die + Con mod healed)
- **Long Rest** — 8 hours; restore all HP, half Hit Dice (min 1), all spell slots, daily uses

# MULTICLASSING (optional)

- **Prereq**: 13+ in primary ability of BOTH current and new class
- XP and PB by total character level
- HP per level by new class
- Pooled spell slots: full + ½ paladin/ranger + ⅓ Eldritch Knight/Arcane Trickster
- Warlock slots tracked separately

# CARRYING CAPACITY

- **Carry**: Str × 15 lb
- **Push/Drag/Lift**: Str × 30 lb
- **Powerful Build** doubles capacity

# STARTING AT HIGHER LEVELS

| Level | Gold | Magic Items |
|---|---|---|
| 2–4 | normal | 1 Common |
| 5–10 | 500 + 1d10×25 | 1 Common, 1 Uncommon |
| 11–16 | 5,000 + 1d10×250 | 2 C, 3 Unc, 1 R |
| 17–20 | 20,000 + 1d10×250 | 2 C, 4 Unc, 3 R, 1 Very Rare |

# QUICK WORKFLOWS

## Build a character
1. Confirm score generation method with DM
2. Class → Background (ASIs+feat) → Species → Final Stats
3. Pick spells (if applicable) and equipment
4. Calculate AC, HP, Initiative, Save mods, Skill mods
5. Pick subclass plan, and identify ASI levels

## Adjudicate an action
1. Auto-success? → describe; no roll
2. Boring failure? → no roll
3. Yes + stakes → set DC (5/10/15/20/25/30) and call check

## Cast a spell
1. Pick the spell from prepared list
2. Spend a slot (or use cantrip / ritual)
3. Roll attack or have target save (Spell Save DC = 8+mod+PB)
4. Apply effect; track Concentration if applicable
