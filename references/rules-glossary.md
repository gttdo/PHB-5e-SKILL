# Rules Glossary — Player Reference

Source: PHB 2024 Rules Glossary / 2024 Basic Rules. The authoritative definitions for game terms. Conditions are stored separately as machine-readable data in `data/conditions.json`.

## Conditions (15 total — see `data/conditions.json`)

Blinded · Charmed · Deafened · Exhaustion · Frightened · Grappled · Incapacitated · Invisible · Paralyzed · Petrified · Poisoned · Prone · Restrained · Stunned · Unconscious

Use `python3 scripts/condition_lookup.py <name>` for the mechanical effects of any condition.

### Quick reference: condition compounds

- **Paralyzed → Incapacitated**
- **Petrified → Incapacitated**
- **Stunned → Incapacitated**
- **Unconscious → Incapacitated + Prone**
- **Incapacitated → no Action / Bonus / Reaction; Concentration broken**

## Key glossary terms (selected)

### Action Economy
- **Action** — your main turn action (Attack, Magic, Dash, etc.)
- **Bonus Action** — only if a feature grants one
- **Reaction** — once per round, on a defined trigger
- **Free Object Interaction** — once per turn, draw/sheath weapon, open door
- **Move** — split your Speed before/after/during your action

### Combat Concepts
- **Armor Class** — target number to hit you
- **Hit Points** — your durability pool
- **Attack Roll** — d20 + ability mod + PB (if proficient) vs AC
- **Damage Roll** — weapon/spell damage dice + ability mod
- **Critical Hit** — natural 20 on attack roll → double the damage dice
- **Saving Throw** — d20 + ability mod + PB (if proficient) vs DC
- **Initiative** — Dex check at start of combat; high → low order
- **Bloodied** — at or below half HP (no innate effect)
- **Concentration** — maintained spell effects; Con save when damaged (DC 10 or half damage, whichever higher)
- **Death Saving Throw** — at 0 HP, d20: 10+ = success; need 3 successes (Stable) or 3 failures (dead)

### Movement
- **Speed** — base movement per turn
- **Difficult Terrain** — costs double movement
- **Climb / Swim** — costs double unless you have a climb or swim Speed
- **Jump** — long jump = Strength score (in feet) with running start; high jump = 3 + Str mod
- **Falling** — 1d6 bludgeoning per 10 ft (max 20d6); land Prone unless damage avoided

### Vision & Light
- **Bright Light** — full vision
- **Dim Light / Lightly Obscured** — Disadvantage on Wis (Perception) sight checks
- **Darkness / Heavily Obscured** — effectively Blinded for sight purposes
- **Darkvision** — see in dim light as bright; in darkness as dim (60 or 120 ft)
- **Blindsight** — see without sight (radius)
- **Truesight** — see through invisibility, illusions, transformation; into Ethereal

### Resting & Healing
- **Short Rest** — 1 hour; spend Hit Dice to heal (1 die + Con mod each)
- **Long Rest** — 8 hours; restore all HP, half Hit Dice (min 1), all expended slots, daily uses
- **Heroic Inspiration** — discrete d20 reroll boon (advantage on a D20 Test)
- **Hit Dice** — pool used during Short Rest healing; recover half max during Long Rest

### Combat Tactics
- **Advantage / Disadvantage** — roll 2d20 keep higher / lower; cancel
- **Cover** — Half (+2 AC, +2 Dex saves); Three-Quarters (+5/+5); Total (untargetable)
- **Opportunity Attack** — Reaction when foe leaves your reach
- **Flanking** — not a default rule in 2024 (optional)

### Damage Types
Acid · Bludgeoning · Cold · Fire · Force · Lightning · Necrotic · Piercing · Poison · Psychic · Radiant · Slashing · Thunder

### Attunement
- Some magic items require **Attunement** (1 hour; usable in a Short Rest)
- Limit: **3 attuned items** at a time
- Tied to one creature; can't be transferred without ending attunement

### Carrying Capacity
- **Carry**: Str × 15 lb
- **Push/Drag/Lift**: Str × 30 lb
- **Encumbered** (variant) — at thresholds of carrying capacity
- **Powerful Build** doubles capacity

### Inspiration
- **Heroic Inspiration** — gain on certain triggers (e.g., Human's Resourceful trait, DM award)
- Spend before a D20 Test for Advantage on it

### Spell Mechanics
- **Spell Save DC** = 8 + spellcasting mod + PB
- **Spell Attack Bonus** = spellcasting mod + PB
- **Concentration** — only one at a time
- **One Slot-Spell Per Turn** — can't cast two leveled spells in same turn (cantrips OK)

## Player Agent Implications

1. **Reach for the glossary** when a rules term feels ambiguous — definitions here are authoritative
2. **Conditions stack as flagged** (Paralyzed includes Incapacitated, etc.) — apply nested effects
3. **Exhaustion is the only stacking condition** — track levels carefully; level 6 = death
4. **Auto-Critical Hits** trigger on attacks within 5 ft against Paralyzed/Unconscious targets — devastating
5. **Concentration check DC** = max(10, half damage taken)
6. **Attunement limit = 3** — plan magic item allocations
7. **Cover** is the most underused mechanic — use ranged + cover for survivability
