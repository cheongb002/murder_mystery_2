---
name: audit-placeholders
description: Use when auditing player-facing documents for residual placeholder names — GM-side working titles like "THE PROTECTOR", "the Chemist", or bare "Researcher's" that should have been substituted with character names ("Diana Marlowe", "Adrian Pemberton", "Felix Bramwell's") before reaching players. Triggers on tasks like "audit for placeholder names", "check for working-title leaks", "find any residual role labels in the player packets", or any pre-distribution sanity check on the production layer.
---

# Auditing for Placeholder Names

The game uses GM-side **working titles** (`THE PROTECTOR`, `THE CLAIMANT`, etc.) throughout the design layer. Player-facing documents must use **character names** (Diana Marlowe, Daniel Ashford, etc.). This skill is the audit pass that catches residuals.

## Scope of player-facing files to audit

```
docs/production/packets/*.md           (16 character packets, skip _template.md)
docs/production/player_intro.md
docs/production/master_roleplay_prompts.md
docs/production/cast_list.md
docs/production/all_cards_reference.md
docs/production/investigator_cards.md
docs/production/props/*.md             (8 prop documents)
```

Skip these — they are GM-side and intentionally use working titles:

```
docs/story_bible.md
docs/information_web.md
docs/locations.md
docs/gm_run_sheet.md
docs/casting.md
docs/characters/*.md
docs/production/prop_list.md
docs/production/pre_game_briefings.md
docs/production/gm_timeline_cheatsheet.md
docs/production/gm_cue_cards.md
docs/production/packets/_template.md
```

## What counts as a placeholder

Any of these forms appearing in a player-facing file:

| Form | Example | Should be |
|---|---|---|
| All-caps | `THE PROTECTOR`, `THE PROTECTOR's` | character name |
| All-caps multi-word | `THE SECOND BOARD MEMBER` | `Jonathan Holst` |
| Sentence-case `the X` | `the Reporter`, `the Fraudster's situation` | character name |
| Sentence-start `The X` | `The Instigator's commission`, `The Witness's pocketed document` | character name |
| Bare capitalised | `Reporter's whistleblower`, `Researcher's suppression`, `Claimant contact` | character name |
| Possessive bare | `Fraudster's domain`, `Heir's grandmother` | `<Name>'s` |

## The 16 working titles and their character names

```
PROTECTOR  →  Diana Marlowe
FRAUDSTER  →  Marcus Calder
INSTIGATOR →  Cordelia Vance
RESEARCHER →  Felix Bramwell
STEWARD    →  Helen Ashby
CHEMIST    →  Adrian Pemberton
WITNESS    →  Albie Finch
LATECOMER  →  Owen Hargrove
PROTÉGÉ    →  Olivia Tremaine
REPORTER   →  Rachel Donovan
CLAIMANT   →  Daniel Ashford
PARTNER    →  Margaret Holroyd
THIEF      →  Margot Ridley
HEIR       →  Theodore Crestline
ANCHOR     →  Beatrice Ellis
SECOND BOARD MEMBER →  Jonathan Holst
```

## How to run the audit

The Grep tool is sufficient. One pattern catches every form:

```
\b(THE |The |the )?(Protector|Fraudster|Steward|Witness|Instigator|Protégé|Protege|Latecomer|Anchor|Reporter|Claimant|Heir|Chemist|Partner|Thief|Researcher|Second Board Member)('s)?\b
```

Plus the all-caps versions (in case `re` is case-sensitive on your platform):

```
\bTHE (PROTECTOR|FRAUDSTER|STEWARD|WITNESS|INSTIGATOR|PROTÉGÉ|PROTEGE|LATECOMER|ANCHOR|REPORTER|CLAIMANT|HEIR|CHEMIST|PARTNER|THIEF|RESEARCHER|SECOND BOARD MEMBER)('S)?\b
```

Restrict the `path` to the player-facing directory list above.

**Each match is a finding** — file, line number, the placeholder, and the character name it should be.

## What to do with findings

Two paths depending on where the placeholder is:

**1. In the source markdown (a packet, prop, or one of the production reference docs).** Apply the substitution to the source file directly. The packets were drafted from the GM-side character files and may still contain leftovers. Use `scripts/substitute_working_titles.py` for a programmatic pass, or hand-edit if it's a one-off.

**2. In a generated/derived file (`all_cards_reference.md`, `investigator_cards.md`).** These regenerate from `scripts/build_all_cards.py` and `scripts/build_investigator_cards.py`. The placeholder almost certainly leaked because the build script's `substitute_working_titles()` function missed a form. Update the substitution function to handle the new pattern; the next regen cleans it up.

The substitution functions in both build scripts should handle four forms per role:
1. `\bTHE {ROLE}('s)?\b`
2. `\b[Tt]he {Title}('s)?\b`
3. `\b{Title}('s)?\b` (bare capitalised — the safety-net catch)
4. Special-case the multi-word `Second Board Member` and the accented `Protégé` separately.

## Verification

After applying fixes and regenerating dependent files, re-run the audit grep. **Zero matches** in the player-facing scope is the target. Any remaining matches are either:
- Legitimate uses (extremely rare — flag and decide)
- New patterns the substitution function still doesn't catch (extend the function)

## Related context

- `scripts/substitute_working_titles.py` — one-shot pass against the source packets
- `scripts/build_all_cards.py` and `scripts/build_investigator_cards.py` — the build pipeline; they call `substitute_working_titles()` during extraction
- `docs/production/packets/_template.md` — documents the substitution convention; intentionally references working titles in design instructions
