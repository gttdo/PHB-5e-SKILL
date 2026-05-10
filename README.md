# PHB 5e Skill

A Claude Code [Skill](https://docs.claude.com/en/docs/agents-and-tools/claude-code/skills) that turns Claude into a **Player's Handbook companion** for **D&D 5e (2024 edition)**.

Bundles procedural knowledge from the PHB 2024 (Basic Rules), machine-readable lookup tables for all 12 classes, 9 species, 4 sample backgrounds, 339 spells, 17 feats, and 15 conditions — plus generator scripts and character templates.

This is a companion to the [DM 5e Skill](https://github.com/gttdo/DM-5e-SKILL): that one runs sessions, this one builds and plays a character.

## What it does

Once the skill loads, Claude can:

- **Build characters** — pick class, species, background, ability scores, equipment
- **Level up** — show features, hit points, PB, spell slots gained at any level
- **Look up spells** — search 339 spells by name, level, school, class, casting time, concentration, ritual
- **Look up feats and conditions** — exact mechanical effects
- **Plan builds** — multiclass prereqs, subclass picks, ASI vs feat trade-offs
- **Roll dice** — d20 with adv/dis, weapon damage, ability checks
- **Adjudicate** — DC tables, action types, advantage rules

## Install

This skill works with the [Claude Agent SDK](https://docs.claude.com/en/api/agent-sdk/overview) or as a Claude Code Skill.

### As a Claude Code Skill (personal)

```bash
mkdir -p ~/.claude/skills
git clone https://github.com/YOUR_USERNAME/phb-5e-skill.git ~/.claude/skills/phb-5e
```

Then in any Claude Code session, ask: *"Help me build a level-3 Wizard"* — the skill activates automatically.

### Project-scoped

```bash
cd your-project
mkdir -p .claude/skills
git clone https://github.com/YOUR_USERNAME/phb-5e-skill.git .claude/skills/phb-5e
```

### Standalone

Even without Claude, the scripts work as standalone CLI tools:

```bash
python3 scripts/spell_lookup.py --class Bard --level 1
python3 scripts/level_up.py --class Wizard --level 5
python3 scripts/character_builder.py --method roll --suggest --seed 42
python3 scripts/condition_lookup.py paralyzed
```

## Layout

```
.
├── SKILL.md                        # Main skill file (auto-loaded by Claude)
├── SKILL-standalone.md             # Single-file variant with all tables inlined
├── README.md                       # This file
├── LICENSE
├── references/                     # Paraphrased PHB 2024 rules by chapter
│   ├── chapter-01-playing-the-game.md
│   ├── chapter-02-creating-a-character.md
│   ├── chapter-03-character-classes.md
│   ├── chapter-04-character-origins.md
│   ├── chapter-05-feats.md
│   ├── chapter-06-equipment.md
│   ├── chapter-07-spells.md
│   └── rules-glossary.md
├── scripts/                        # Python 3 utilities (stdlib only)
│   ├── dice.py                     # Dice roller (adv/dis supported)
│   ├── character_builder.py        # Score generator + class suggester
│   ├── level_up.py                 # Per-level features and slots
│   ├── spell_lookup.py             # Spell search across 339 spells
│   ├── spell_slots.py              # Slot progression by class/level
│   ├── feat_lookup.py              # Feat browser
│   ├── condition_lookup.py         # Condition effect lookup
│   ├── proficiency.py              # PB by level
│   └── ability_check.py            # Skill suggestion + roll
├── data/                           # JSON lookup tables
│   ├── classes.json                # 12 classes with level-1-20 features
│   ├── species.json                # 9 species with traits
│   ├── backgrounds.json            # 4 backgrounds
│   ├── feats.json                  # 17 feats
│   ├── spells.json                 # 339 spells (full metadata)
│   ├── conditions.json             # 15 conditions with effects
│   └── tables.json                 # Mods, PB, XP, slots, skills, sizes, cover, travel
└── templates/                      # Markdown scaffolds
    ├── character_sheet.md
    ├── character_concept.md
    ├── spell_card.md
    ├── level_up_log.md
    └── subclass_brainstorm.md
```

## Example: spell lookup

```
$ python3 scripts/spell_lookup.py --name fireball -v

Found 2 spell(s)
Fireball                        [L3 Evocation]  Sorcerer, Wizard
  Casting: Action | Range: 150 feet | Components: V, S, M (a ball of bat guano and sulfur) | Duration: Instantaneous
Delayed Blast Fireball          [L7 Evocation]  Sorcerer, Wizard
  Casting: Action | Range: 150 feet | Components: V, S, M (...) | Duration: Concentration, up to 1 minute
```

## Example: leveling up

```
$ python3 scripts/level_up.py --class Wizard --level 5

Class: Wizard  (full caster)
Hit Die: d6   Saves: Intelligence, Wisdom

Level 5   PB +3
  - Memorize Spell
  Spell Slots: L1:4, L2:3, L3:2
```

## Example: character builder

```
$ python3 scripts/character_builder.py --method roll --suggest --seed 42

Method: rolled (4d6 drop lowest)
Scores (unassigned): [13, 7, 18, 14, 4, 12]

Ability         Score   Mod
------------------------------
Strength           13  +1
Dexterity           7  -2
Constitution       18  +4
Intelligence       14  +2
Wisdom              4  -3
Charisma           12  +1

Top class fits (by primary ability total):
  Paladin      primary=Strength/Charisma  total=25  complexity=Average
  Fighter      primary=Strength/Dexterity  total=20  complexity=Low
  ...
```

## Coverage

| PHB 2024 Chapter | Status |
|---|---|
| Ch. 1 — Playing the Game | ✅ Full |
| Ch. 2 — Creating a Character | ✅ Full (incl. multiclassing) |
| Ch. 3 — Character Classes | ✅ All 12 classes, level 1-20 features |
| Ch. 4 — Character Origins | ✅ 4 backgrounds + 9 species (full PHB has 16 + 10) |
| Ch. 5 — Feats | ✅ 17 feats (Basic Rules subset of PHB) |
| Ch. 6 — Equipment | ✅ Full (incl. weapon mastery) |
| Ch. 7 — Spells | ✅ Rules + 339 spell metadata |
| Rules Glossary | ✅ Conditions + key terms |
| Appendix A — Multiverse | ❌ Not included (DM territory) |
| Appendix B — Creature Stat Blocks | ❌ Not included (MM territory) |

To extend coverage, drop additional reference notes into `references/` and they'll be auto-discoverable by the skill.

## Requirements

- **Python 3.8+** (stdlib only, no `pip install`)
- A Claude Code, Agent SDK, or Claude API integration (or just run the scripts standalone)

## Legal

This project paraphrases and references rules from the **Player's Handbook (2024 edition)** by Wizards of the Coast. No copyrighted prose is reproduced verbatim beyond short quotations and standard rules tables (which are factual/mechanical). Buy the actual PHB to get the full text, art, and flavor — this skill is a companion, not a substitute.

- D&D, Dungeons & Dragons, and related marks are trademarks of Wizards of the Coast.
- This is an unofficial, fan-made tool. Not affiliated with or endorsed by Wizards of the Coast.

## License

MIT — see [LICENSE](LICENSE).

## Contributing

Issues and PRs welcome. Particularly useful contributions:

- Filling out the remaining 12 backgrounds from the full PHB
- Adding the 10th species (Aasimar) and any setting-specific species
- Expanding the feat list with the full PHB 2024 catalog
- Subclass progression data per class
- Additional templates (e.g., NPC contact tracker, party bond grid)

Please paraphrase rather than copy PHB text verbatim.
