---
name: audit-placeholders
description: Use when auditing player-facing documents for residual placeholder names — GM-side working titles like "THE PROTECTOR", "the Chemist", or bare "Researcher's" that should have been substituted with character names ("Diana Marlowe", "Adrian Pemberton", "Felix Bramwell's") before reaching players. Triggers on tasks like "audit for placeholder names", "check for working-title leaks", "find any residual role labels in the player packets", or any pre-distribution sanity check on the production layer.
---

# Auditing for Placeholder Names

The game uses GM-side **working titles** (`THE PROTECTOR`, `THE CLAIMANT`, etc.) throughout the design layer. Player-facing documents must use **character names** (Diana Marlowe, Daniel Ashford, etc.). This skill catches residuals via a Python audit script — no per-file Claude reads required.

## How to run the audit

```
python scripts/audit_placeholders.py
```

The script:

- scans every player-facing markdown file (16 packets, the production reference docs, the 8 prop documents, the all-cards reference, the investigator cards)
- skips GM-side files (story_bible, information_web, locations, gm_run_sheet, casting, characters/, prop_list, the GM-side production docs, and `_template.md`) — those intentionally use working titles
- reports findings as `file:line: 'matched text' -> 'suggested name' (role: X)`
- exits **0** if clean, **1** if any placeholders found

Add `-q` for errors-only output suitable for CI / pre-commit checks.

## What the script catches

Three forms per role, plus the Protégé/Second-Board-Member special cases:

| Form | Example | Becomes |
|---|---|---|
| All-caps | `THE PROTECTOR`, `THE PROTECTOR'S` | `Diana Marlowe` / `Diana Marlowe's` |
| Sentence-case `[Tt]he X` | `the Reporter`, `The Instigator's commission` | `Rachel Donovan` / `Cordelia Vance's commission` |
| Bare capitalised | `Researcher's suppression`, `Claimant contact` | `Felix Bramwell's suppression` / `Daniel Ashford contact` |

Roles handled (16): PROTECTOR, FRAUDSTER, INSTIGATOR, RESEARCHER, STEWARD, CHEMIST, WITNESS, LATECOMER, REPORTER, CLAIMANT, PARTNER, THIEF, HEIR, ANCHOR, PROTÉGÉ, SECOND BOARD MEMBER.

## What to do with findings

Two paths depending on where the placeholder lives:

**1. In a source markdown** (`docs/production/packets/*.md` or `docs/production/props/*.md`).
The packets/props are the canonical source. Edit the source file directly to replace the placeholder. For batch fixes against the packets, `scripts/substitute_working_titles.py` runs the substitution programmatically across all 16 packet files.

**2. In a derived/generated file** (`docs/production/all_cards_reference.md`, `docs/production/investigator_cards.md`).
These regenerate from the source via `scripts/build_all_cards.py` and `scripts/build_investigator_cards.py`. The placeholder is almost certainly leaking because the build script's `substitute_working_titles()` function missed a form. Update the substitution function to handle the new pattern; the next regeneration will be clean.

The substitution functions in both build scripts should handle four forms per role:
1. `\bTHE {ROLE}('S)?\b`
2. `\b[Tt]he {Title}('s)?\b`
3. `\b{Title}('s)?\b` (bare capitalised — the safety-net catch)
4. Special-case `Second Board Member` (multi-word) and `Protégé` (accent) separately.

After applying fixes, re-run `python scripts/audit_placeholders.py` until it exits 0.

## Verification

The audit is the verification: if `audit_placeholders.py` exits 0 and reports "No placeholders found", the player-facing scope is clean. Any non-zero exit means there's still a leak; the reported file:line points to it directly.

## Related context

- `scripts/audit_placeholders.py` — the script (this skill's runtime)
- `scripts/substitute_working_titles.py` — one-shot pass against the source packets
- `scripts/build_all_cards.py` and `scripts/build_investigator_cards.py` — the build pipeline; they call `substitute_working_titles()` during extraction
- `docs/production/packets/_template.md` — documents the substitution convention; intentionally references working titles in design instructions and is excluded from the audit
