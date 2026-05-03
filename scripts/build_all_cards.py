#!/usr/bin/env python
"""Build the all-cards reference document.

Pulls every character card (from packets) and every location card (from locations.md)
into a single printable reference file at docs/production/all_cards_reference.md.
"""
from __future__ import annotations

import re
from pathlib import Path

PROJECT = Path(__file__).resolve().parent.parent
PACKETS_DIR = PROJECT / "docs" / "production" / "packets"
LOCATIONS = PROJECT / "docs" / "locations.md"
OUTPUT = PROJECT / "docs" / "production" / "all_cards_reference.md"

CHARACTER_NAMES = {
    "adrian_pemberton": "Adrian Pemberton",
    "albie_finch": "Albie Finch",
    "beatrice_ellis": "Beatrice Ellis",
    "cordelia_vance": "Cordelia Vance",
    "daniel_ashford": "Daniel Ashford",
    "diana_marlowe": "Diana Marlowe",
    "felix_bramwell": "Felix Bramwell",
    "helen_ashby": "Helen Ashby",
    "jonathan_holst": "Jonathan Holst",
    "marcus_calder": "Marcus Calder",
    "margaret_holroyd": "Margaret Holroyd",
    "margot_ridley": "Margot Ridley",
    "olivia_tremaine": "Olivia Tremaine",
    "owen_hargrove": "Owen Hargrove",
    "rachel_donovan": "Rachel Donovan",
    "theodore_crestline": "Theodore Crestline",
}

# GM-side working titles used in locations.md and other internal docs.
# Substituted with character names for player-facing output. Order matters:
# multi-word phrases come before single-word ones; the "the X" form is handled
# separately from the all-caps "THE X" form.
ROLE_TO_NAME: dict[str, str] = {
    "PROTECTOR": "Diana Marlowe",
    "FRAUDSTER": "Marcus Calder",
    "INSTIGATOR": "Cordelia Vance",
    "RESEARCHER": "Felix Bramwell",
    "STEWARD": "Helen Ashby",
    "CHEMIST": "Adrian Pemberton",
    "WITNESS": "Albie Finch",
    "LATECOMER": "Owen Hargrove",
    "REPORTER": "Rachel Donovan",
    "CLAIMANT": "Daniel Ashford",
    "PARTNER": "Margaret Holroyd",
    "THIEF": "Margot Ridley",
    "HEIR": "Theodore Crestline",
    "ANCHOR": "Beatrice Ellis",
}


def substitute_working_titles(text: str) -> str:
    """Replace GM-side working titles with player-facing character names.

    Handles four forms:
      1. THE X (all-caps, e.g. "THE PROTECTOR") — definitive role label.
      2. the X (sentence-case, e.g. "the Protector's motive") — possessive/role form.
      3. THE SECOND BOARD MEMBER / the Second Board Member — multi-word special case.
      4. Bare "X" appearing in cipher-reference list patterns ("+ Anchor + Reporter +").

    Bare single capitalised role words outside list patterns are NOT substituted —
    that's too risky (could match unrelated capitalised English).
    """
    # Multi-word: handle Second Board Member explicitly
    text = text.replace("THE SECOND BOARD MEMBER", "Jonathan Holst")
    text = text.replace("the Second Board Member", "Jonathan Holst")

    # All four forms per role: THE X / [Tt]he X / bare X / X's possessive
    for role, name in ROLE_TO_NAME.items():
        title = role.title()
        # All-caps "THE PROTECTOR" and "THE PROTECTOR's"
        text = re.sub(rf"\bTHE {role}('s)?\b", lambda m, n=name: f"{n}{m.group(1) or ''}", text)
        # Sentence-case '[Tt]he Protector' and '[Tt]he Protector's'
        text = re.sub(rf"\b[Tt]he {title}('s)?\b", lambda m, n=name: f"{n}{m.group(1) or ''}", text)
        # Bare capitalised 'Protector' and 'Protector's' — catches notebook
        # entries ('Researcher's suppression', 'Claimant contact') and titles
        # ('The Instigator's commission' once 'The' has been consumed above
        # would still leave bare 'Instigator's' if the pattern misses; this
        # is a safety net).
        text = re.sub(rf"\b{title}('s)?\b", lambda m, n=name: f"{n}{m.group(1) or ''}", text)

    # Protégé special-case (.title() doesn't preserve the é correctly)
    text = re.sub(r"\b[Tt]he Prot[ée]g[ée]('s)?\b", lambda m: f"Olivia Tremaine{m.group(1) or ''}", text)
    text = re.sub(r"\bTHE PROT[ÉE]G[ÉE]('s)?\b", lambda m: f"Olivia Tremaine{m.group(1) or ''}", text)
    text = re.sub(r"\bProt[ée]g[ée]('s)?\b", lambda m: f"Olivia Tremaine{m.group(1) or ''}", text)

    # Bare-role list patterns: "X + Y + Z" or "X, Y, Z" sequences in cross-references.
    # Only substitute if surrounded by ' + ' or ', ' separators (cipher-fragment lists).
    bare_pattern = re.compile(
        r"(?<=[\s+,])(" + "|".join(re.escape(r.title()) for r in ROLE_TO_NAME) + r")(?=\s*[+,])"
    )
    text = bare_pattern.sub(lambda m: ROLE_TO_NAME[m.group(1).upper()], text)

    # Also handle "Anchor + Reporter +" where the leading word follows "the":
    # we substituted "the Anchor" -> "Beatrice Ellis" first, leaving "Beatrice Ellis + Reporter + Researcher".
    # The bare pattern above catches "+ Reporter +" but the trailing word ("Researcher") needs a final pass
    # for ", Y" or "+ Y" at end-of-list.
    end_pattern = re.compile(
        r"(?<=[\s+,]\s)(" + "|".join(re.escape(r.title()) for r in ROLE_TO_NAME) + r")(?=\b)"
    )
    text = end_pattern.sub(lambda m: ROLE_TO_NAME[m.group(1).upper()], text)

    return text


def extract_packet_cards_section(packet_path: Path) -> str | None:
    """Return the cards section text from a packet (between '## Your cards' and '## Your Voluntary Disclosure')."""
    text = packet_path.read_text(encoding="utf-8")
    match = re.search(
        r"## Your cards \(player-held\)\n(.*?)(?=## Your Voluntary Disclosure)",
        text,
        re.DOTALL,
    )
    if not match:
        return None
    return match.group(1).strip()


def extract_location_section(text: str) -> str | None:
    """Return the locations content (between first '## LOCATION' and '## DESIGN PRINCIPLES')."""
    match = re.search(r"(## LOCATION 1.*?)(?=## DESIGN PRINCIPLES|\Z)", text, re.DOTALL)
    if not match:
        return None
    return match.group(1).strip()


def ensure_blank_lines_before_lists(text: str) -> str:
    """Insert a blank line before any list item if the prior line is non-empty non-list content.

    The Python-markdown ``md_in_html`` extension is stricter than the top-level parser:
    inside a ``<div markdown="1">`` block, a list immediately following a paragraph
    (no blank-line separator) is parsed as part of the paragraph, with the dashes
    surviving as literal text. The packets render correctly without this fix because
    they are not wrapped in HTML; the all-cards reference needs it.
    """
    lines = text.split("\n")
    out: list[str] = []
    for line in lines:
        stripped = line.lstrip()
        is_list = stripped.startswith("- ") or stripped.startswith("* ")
        if is_list and out:
            prev = out[-1]
            prev_stripped = prev.lstrip()
            prev_is_list = prev_stripped.startswith("- ") or prev_stripped.startswith("* ")
            if prev.strip() != "" and not prev_is_list:
                out.append("")
        out.append(line)
    return "\n".join(out)


def reformat_card_section(section: str, character_name: str) -> str:
    """Reformat a packet's cards section.

    - Strip the player-prefatory sentences (the 'You hold the cards...' boilerplate).
    - Wrap each card in a class='card' div and downgrade '### Card N — Title' to bold so card boundaries print cleanly.
    - Strip trailing '---' horizontal-rule separators inside cards (otherwise they render as ugly inner hr lines).
    - Insert blank lines before lists so md_in_html renders bullets correctly inside the div.
    """
    # Strip the standard boilerplate paragraphs (everything before the first card heading).
    section = re.sub(
        r"^.*?(?=### Card \d+)",
        "",
        section,
        count=1,
        flags=re.DOTALL,
    )
    # Split into card blocks
    card_blocks = re.split(r"(?=### Card \d+ )", section)
    out_blocks: list[str] = []
    for block in card_blocks:
        block = block.strip()
        if not block.startswith("### Card"):
            continue
        # Replace "### Card N — Title" with stronger header that includes character name
        block = re.sub(
            r"^### (Card \d+ — [^\n]+)",
            rf"#### {character_name} — \1",
            block,
            count=1,
        )
        # Strip trailing standalone '---' separator lines (they become ugly <hr> inside card frames)
        block = re.sub(r"\n\s*---\s*$", "", block.strip())
        # Ensure lists are properly preceded by blank lines (for md_in_html inside divs)
        block = ensure_blank_lines_before_lists(block)
        out_blocks.append(f'<div class="card" markdown="1">\n\n{block}\n\n</div>')
    return "\n\n".join(out_blocks)


def reformat_locations_section(section: str) -> str:
    """Reformat the locations section for all-cards print.

    - Each location's '### Card N — Title' becomes a self-contained card block.
    - Preserve location-level headings.
    """
    # Walk through the section line-by-line, identifying location headers and card headers.
    out_lines: list[str] = []
    current_location: str | None = None
    current_card_lines: list[str] = []

    def flush_card() -> None:
        if current_card_lines:
            body = ensure_blank_lines_before_lists("\n".join(current_card_lines))
            out_lines.append('<div class="card" markdown="1">')
            out_lines.append("")
            out_lines.extend(body.split("\n"))
            out_lines.append("")
            out_lines.append("</div>")
            out_lines.append("")
            current_card_lines.clear()

    for raw in section.splitlines():
        line = raw.rstrip()
        if line.startswith("## LOCATION"):
            flush_card()
            # Promote location header
            out_lines.append("")
            out_lines.append(f"### {line.lstrip('# ').strip()}")
            out_lines.append("")
            current_location = line
            continue
        if line.startswith("### Card "):
            flush_card()
            # Card heading — include location name for clarity
            location_label = ""
            if current_location:
                # Pull "LOCATION N — NAME" from the line
                m = re.match(r"## (LOCATION \d+) — (.+)", current_location)
                if m:
                    location_label = f"{m.group(1)} ({m.group(2)}) — "
            heading = line.lstrip("# ").strip()
            current_card_lines.append(f"#### {location_label}{heading}")
            current_card_lines.append("")
            continue
        if line.startswith("**Cross-references:**"):
            # Cross-reference paragraphs at the end of each location — keep with prior card
            current_card_lines.append(line)
            continue
        # Default: append to current card body if we're inside one, else outer
        if current_card_lines:
            current_card_lines.append(line)
        else:
            out_lines.append(line)

    flush_card()
    return "\n".join(out_lines)


def main() -> int:
    pieces: list[str] = []

    pieces.append("# All Clue Cards — Reference and Handouts")
    pieces.append("")
    pieces.append(
        "*Comprehensive reference for every clue card in the game — character decks "
        "(player-held) and location decks (GM-held). Use this as a GM lookup during "
        "play, or print and cut along the card boundaries to create physical handouts. "
        "Each card prints as a self-contained block; the page-break-inside CSS rule "
        "prevents cards from being split across pages.*"
    )
    pieces.append("")
    pieces.append("---")
    pieces.append("")
    pieces.append("## Part 1 — Character Cards (player-held)")
    pieces.append("")
    pieces.append(
        "*Each player holds these cards in their packet; when investigated, the player "
        "surfaces the next undrawn card. Reproduced here for GM reference and optional "
        "physical use. If you choose to print and hand cards physically, give the "
        "investigator the slip and let them keep it; tracking which cards have been "
        "drawn becomes self-evident.*"
    )
    pieces.append("")

    for stem, name in sorted(CHARACTER_NAMES.items(), key=lambda x: x[1]):
        packet_path = PACKETS_DIR / f"{stem}.md"
        if not packet_path.exists():
            print(f"[skip] missing packet: {packet_path}")
            continue
        section = extract_packet_cards_section(packet_path)
        if not section:
            print(f"[warn] no cards section found in: {packet_path}")
            continue
        # Substitute residual working titles in the extracted packet content
        # (the packets may still contain 'The Instigator's commission' and
        # similar leftovers that survived the original substitution pass).
        section = substitute_working_titles(section)
        pieces.append(f"### {name}")
        pieces.append("")
        pieces.append(reformat_card_section(section, name))
        pieces.append("")

    pieces.append("---")
    pieces.append("")
    pieces.append("## Part 2 — Location Cards (GM-held)")
    pieces.append("")
    pieces.append(
        "*Each location is a separate deck of Observable cards. When a player spends an "
        "AP to investigate a location, the GM draws the next card and surfaces its "
        "content (or hands the card directly to the investigator). Multiple players "
        "may hold the same location card — locations cannot be Elicited and there is "
        "no exclusive ownership.*"
    )
    pieces.append("")

    loc_text = LOCATIONS.read_text(encoding="utf-8")
    loc_section = extract_location_section(loc_text)
    if loc_section:
        loc_section = substitute_working_titles(loc_section)
        pieces.append(reformat_locations_section(loc_section))

    OUTPUT.write_text("\n".join(pieces) + "\n", encoding="utf-8")
    print(f"Wrote {OUTPUT} ({len(pieces)} blocks)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
