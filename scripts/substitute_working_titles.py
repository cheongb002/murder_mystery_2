#!/usr/bin/env python
"""Substitute lowercase GM-side working titles with character names in player-facing packets.

Earlier passes substituted the all-caps versions (THE PROTECTOR -> Diana Marlowe). This pass
catches the lowercase variants (the Chemist, the Reporter, etc.) that still appear inside
card-content sections where they leak GM-side design language into player-readable text.

Run: python scripts/substitute_working_titles.py
"""
from __future__ import annotations

import re
from pathlib import Path

PROJECT = Path(__file__).resolve().parent.parent
PACKETS_DIR = PROJECT / "docs" / "production" / "packets"

# Order: longer phrases first so we don't partially match "Second Board Member" -> ...
SUBSTITUTIONS = [
    ("the Second Board Member", "Jonathan Holst"),
    ("the Protector", "Diana Marlowe"),
    ("the Fraudster", "Marcus Calder"),
    ("the Instigator", "Cordelia Vance"),
    ("the Researcher", "Felix Bramwell"),
    ("the Steward", "Helen Ashby"),
    ("the Chemist", "Adrian Pemberton"),
    ("the Witness", "Albie Finch"),
    ("the Latecomer", "Owen Hargrove"),
    ("the Protégé", "Olivia Tremaine"),
    ("the Protege", "Olivia Tremaine"),
    ("the Reporter", "Rachel Donovan"),
    ("the Claimant", "Daniel Ashford"),
    ("the Partner", "Margaret Holroyd"),
    ("the Thief", "Margot Ridley"),
    ("the Anchor", "Beatrice Ellis"),
    # "the Heir" handled with care — the bare phrase also appears in "the Crestline heir"
    # contexts. Substitute only when capitalised "Heir" indicates the role label.
    ("the Heir", "Theodore Crestline"),
]

# Phrases to remove entirely — these are GM design parentheticals like "Adrian Pemberton (the Chemist)".
# After main substitution, "Adrian Pemberton (Adrian Pemberton)" would result; clean those up too.
DUPLICATE_PARENTHETICAL_PATTERN = re.compile(r"\s*\(([^)]+)\)\s*", re.UNICODE)


def fix_duplicate_parentheticals(text: str) -> str:
    """If substitution produced 'X (X)', collapse to just 'X'."""
    def replacer(match: re.Match) -> str:
        # The text immediately before the paren — find the last word group
        full = match.group(0)
        inner = match.group(1).strip()
        # Look at the substring of text up to the start of this match
        start = match.start()
        # We want to detect 'NAME (NAME)' patterns. Easier to do post-hoc with full pass.
        return full
    # Simpler: regex-replace patterns like "Word Word (Word Word)" where they are identical
    return re.sub(
        r"((?:[A-Z][a-zé]+(?:\s[A-Z][a-zé]+)+))\s*\(\1\)",
        r"\1",
        text,
    )


def substitute_in_file(path: Path) -> tuple[int, list[str]]:
    text = path.read_text(encoding="utf-8")
    original = text
    changes: list[str] = []
    for phrase, replacement in SUBSTITUTIONS:
        # Match the phrase as a whole word/phrase (avoid e.g. "the Heiress")
        pattern = re.compile(re.escape(phrase) + r"(?![a-zA-ZéÉ])")
        new_text, count = pattern.subn(replacement, text)
        if count:
            changes.append(f"  {phrase!r} -> {replacement!r}  ({count}x)")
            text = new_text
    text = fix_duplicate_parentheticals(text)
    if text != original:
        path.write_text(text, encoding="utf-8")
    return len([c for c in changes if c]), changes


def main() -> int:
    total_subs = 0
    for path in sorted(PACKETS_DIR.glob("*.md")):
        if path.name == "_template.md":
            continue
        n, changes = substitute_in_file(path)
        if changes:
            total_subs += n
            print(f"\n{path.name}:")
            for c in changes:
                print(c)
    print(f"\nTotal phrases substituted across packets: {total_subs}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
