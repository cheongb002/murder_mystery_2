#!/usr/bin/env python
"""Audit player-facing markdown for residual GM-side working titles.

The game uses GM-side working titles (THE PROTECTOR, the Chemist, etc.)
throughout the design layer. Player-facing files must use character
names instead. This script scans the production layer's player-facing
files for any residual and reports findings as file:line:match for
quick review.

Usage:
    python scripts/audit_placeholders.py        # audit + report
    python scripts/audit_placeholders.py -q     # quiet (errors only)

Exit codes:
    0 = no placeholders found
    1 = at least one placeholder found
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

PROJECT = Path(__file__).resolve().parent.parent

# Roles -> player-facing character names. Order matters: longer phrases first
# so 'Second Board Member' is checked before single-word matches.
ROLE_TO_NAME: list[tuple[str, str]] = [
    ("SECOND BOARD MEMBER", "Jonathan Holst"),
    ("PROTECTOR", "Diana Marlowe"),
    ("FRAUDSTER", "Marcus Calder"),
    ("INSTIGATOR", "Cordelia Vance"),
    ("RESEARCHER", "Felix Bramwell"),
    ("STEWARD", "Helen Ashby"),
    ("CHEMIST", "Adrian Pemberton"),
    ("WITNESS", "Albie Finch"),
    ("LATECOMER", "Owen Hargrove"),
    ("REPORTER", "Rachel Donovan"),
    ("CLAIMANT", "Daniel Ashford"),
    ("PARTNER", "Margaret Holroyd"),
    ("THIEF", "Margot Ridley"),
    ("HEIR", "Theodore Crestline"),
    ("ANCHOR", "Beatrice Ellis"),
    # Protégé handled with separate accent-aware patterns below
]

PROTEGE_NAME = "Olivia Tremaine"


def player_facing_files() -> list[Path]:
    """Markdown files where placeholders should not appear.

    GM-side files (story_bible, information_web, locations, gm_run_sheet,
    casting, characters/, prop_list, the GM production references, and the
    packets _template) are excluded — they intentionally use working titles.
    """
    files: list[Path] = []

    packets_dir = PROJECT / "docs" / "production" / "packets"
    for f in sorted(packets_dir.glob("*.md")):
        if f.name != "_template.md":
            files.append(f)

    prod = PROJECT / "docs" / "production"
    for name in (
        "player_intro.md",
        "master_roleplay_prompts.md",
        "cast_list.md",
        "all_cards_reference.md",
        "investigator_cards.md",
    ):
        p = prod / name
        if p.exists():
            files.append(p)

    props_dir = prod / "props"
    if props_dir.exists():
        for f in sorted(props_dir.glob("*.md")):
            files.append(f)

    return files


def build_patterns() -> list[tuple[re.Pattern[str], str, str]]:
    """Compile (regex, role-uppercase, character-name) tuples for every form.

    Three forms per role:
      - All-caps:    THE X (with optional 'S possessive)
      - Sentence:    [Tt]he X (with optional 's)
      - Bare:        X (with optional 's, e.g. 'Researcher's suppression')
    """
    patterns: list[tuple[re.Pattern[str], str, str]] = []
    for role, name in ROLE_TO_NAME:
        title = role.title()  # "PROTECTOR" -> "Protector"
        patterns.append((re.compile(rf"\bTHE {role}('S)?\b"), role, name))
        patterns.append((re.compile(rf"\b[Tt]he {title}('s)?\b"), role, name))
        patterns.append((re.compile(rf"\b{title}('s)?\b"), role, name))

    # Protégé: accented and non-accented forms
    patterns.append(
        (re.compile(r"\bTHE PROT[ÉE]G[ÉE]('S)?\b"), "PROTEGE", PROTEGE_NAME)
    )
    patterns.append(
        (re.compile(r"\b[Tt]he Prot[ée]g[ée]('s)?\b"), "PROTEGE", PROTEGE_NAME)
    )
    patterns.append(
        (re.compile(r"\bProt[ée]g[ée]('s)?\b"), "PROTEGE", PROTEGE_NAME)
    )
    return patterns


def audit_file(
    path: Path,
    patterns: list[tuple[re.Pattern[str], str, str]],
) -> list[tuple[int, str, str, str]]:
    """Return [(line_num, matched_text, role, suggested_name), ...]."""
    findings: list[tuple[int, str, str, str]] = []
    try:
        text = path.read_text(encoding="utf-8")
    except OSError as e:
        print(f"[warn] cannot read {path}: {e}", file=sys.stderr)
        return findings

    for line_num, line in enumerate(text.splitlines(), start=1):
        for pattern, role, name in patterns:
            for m in pattern.finditer(line):
                findings.append((line_num, m.group(0), role, name))
    return findings


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("-q", "--quiet", action="store_true", help="errors only")
    args = parser.parse_args()

    files = player_facing_files()
    patterns = build_patterns()

    total_findings = 0
    files_with_findings = 0

    for path in files:
        findings = audit_file(path, patterns)
        if not findings:
            continue
        files_with_findings += 1
        total_findings += len(findings)
        rel = path.relative_to(PROJECT)
        if not args.quiet:
            print(f"\n{rel}:")
            for line_num, match, role, name in findings:
                print(f"  line {line_num}: {match!r} -> {name!r} (role: {role})")

    if total_findings == 0:
        if not args.quiet:
            print(f"Audited {len(files)} player-facing files. No placeholders found.")
        return 0

    print(
        f"\n{total_findings} placeholder(s) in {files_with_findings} of "
        f"{len(files)} files.",
        file=sys.stderr,
    )
    return 1


if __name__ == "__main__":
    sys.exit(main())
