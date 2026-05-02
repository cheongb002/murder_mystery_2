#!/usr/bin/env python
"""Build the investigator-handout version of every clue card.

Each card is produced from the investigator's perspective — the investigator
holds the card while a scene plays out, then returns it for the next person.

Transformations:
- Elicited cards: include the trigger prompt + framing direction; STRIP the
  reveal content (bullets stay with the holder, who has them in their packet).
- Observable cards (character-held): include the observation directly + a note
  on how the holder will respond if pushed.
- Observable cards (location-held): include the observation directly; no
  roleplay direction (locations do not act).

Run: python scripts/build_investigator_cards.py
"""
from __future__ import annotations

import re
from pathlib import Path

PROJECT = Path(__file__).resolve().parent.parent
PACKETS_DIR = PROJECT / "docs" / "production" / "packets"
LOCATIONS = PROJECT / "docs" / "locations.md"
OUTPUT = PROJECT / "docs" / "production" / "investigator_cards.md"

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

# Per-character pronouns. Used to convert second-person holder text in source
# packets ("the investigator asks whether you've noticed X") into clean
# investigator-handout text ("Ask Adrian whether he's noticed X").
PRONOUNS: dict[str, dict[str, str]] = {
    "Adrian Pemberton": {"subj": "he", "obj": "him", "poss": "his", "poss_pron": "his", "refl": "himself"},
    "Albie Finch": {"subj": "he", "obj": "him", "poss": "his", "poss_pron": "his", "refl": "himself"},
    "Beatrice Ellis": {"subj": "she", "obj": "her", "poss": "her", "poss_pron": "hers", "refl": "herself"},
    "Cordelia Vance": {"subj": "she", "obj": "her", "poss": "her", "poss_pron": "hers", "refl": "herself"},
    "Daniel Ashford": {"subj": "he", "obj": "him", "poss": "his", "poss_pron": "his", "refl": "himself"},
    "Diana Marlowe": {"subj": "she", "obj": "her", "poss": "her", "poss_pron": "hers", "refl": "herself"},
    "Felix Bramwell": {"subj": "he", "obj": "him", "poss": "his", "poss_pron": "his", "refl": "himself"},
    "Helen Ashby": {"subj": "she", "obj": "her", "poss": "her", "poss_pron": "hers", "refl": "herself"},
    "Jonathan Holst": {"subj": "he", "obj": "him", "poss": "his", "poss_pron": "his", "refl": "himself"},
    "Marcus Calder": {"subj": "he", "obj": "him", "poss": "his", "poss_pron": "his", "refl": "himself"},
    "Margaret Holroyd": {"subj": "she", "obj": "her", "poss": "her", "poss_pron": "hers", "refl": "herself"},
    "Margot Ridley": {"subj": "she", "obj": "her", "poss": "her", "poss_pron": "hers", "refl": "herself"},
    "Olivia Tremaine": {"subj": "she", "obj": "her", "poss": "her", "poss_pron": "hers", "refl": "herself"},
    "Owen Hargrove": {"subj": "he", "obj": "him", "poss": "his", "poss_pron": "his", "refl": "himself"},
    "Rachel Donovan": {"subj": "she", "obj": "her", "poss": "her", "poss_pron": "hers", "refl": "herself"},
    "Theodore Crestline": {"subj": "he", "obj": "him", "poss": "his", "poss_pron": "his", "refl": "himself"},
}

# Re-use working-title substitution rules (locations.md uses them).
ROLE_TO_NAME = {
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
    text = text.replace("THE SECOND BOARD MEMBER", "Jonathan Holst")
    text = text.replace("the Second Board Member", "Jonathan Holst")
    for role, name in ROLE_TO_NAME.items():
        text = re.sub(rf"THE {role}\b", name, text)
        text = re.sub(rf"\bthe {role.title()}\b", name, text)
    text = re.sub(r"\bthe Protégé\b", "Olivia Tremaine", text)
    text = re.sub(r"THE PROTÉGÉ\b", "Olivia Tremaine", text)
    bare_pattern = re.compile(
        r"(?<=[\s+,])(" + "|".join(re.escape(r.title()) for r in ROLE_TO_NAME) + r")(?=\s*[+,])"
    )
    text = bare_pattern.sub(lambda m: ROLE_TO_NAME[m.group(1).upper()], text)
    return text


def lowercase_first(s: str) -> str:
    if not s:
        return s
    return s[0].lower() + s[1:] if not s.startswith("the ") else s


def substitute_holder_pronouns(text: str, character: str) -> str:
    """Convert second-person references to the holder into per-character third-person.

    Order: contractions and 'thank-you' first (so 'than you're' doesn't break);
    then possessives; then object positions; then compound 'you {aux}' for
    subject-verb agreement; then 'you {bare-verb}' conjugation; finally bare
    'you' -> subject pronoun.
    """
    p = PRONOUNS.get(character)
    if not p:
        p = {"subj": "they", "obj": "them", "poss": "their", "refl": "themselves"}

    subj = p["subj"]
    Subj = subj.capitalize()
    obj = p["obj"]

    # Protect "thank-you" / "thank you" idioms from being substituted.
    text = re.sub(r"\bthank[ -]?you\b", "THANKYOU_LITERAL", text)
    text = re.sub(r"\bThank[ -]?you\b", "THANKYOU_LITERAL_CAP", text)

    # Contractions first (so 'than you're' doesn't get caught by object-after-prep)
    text = re.sub(r"\byou've\b", f"{subj} has", text)
    text = re.sub(r"\bYou've\b", f"{Subj} has", text)
    text = re.sub(r"\byou're\b", f"{subj}'s", text)
    text = re.sub(r"\bYou're\b", f"{Subj}'s", text)
    text = re.sub(r"\byou'll\b", f"{subj}'ll", text)
    text = re.sub(r"\bYou'll\b", f"{Subj}'ll", text)
    text = re.sub(r"\byou'd\b", f"{subj}'d", text)
    text = re.sub(r"\bYou'd\b", f"{Subj}'d", text)

    # Possessives and reflexives
    text = re.sub(r"\byourself\b", p["refl"], text)
    text = re.sub(r"\bYourself\b", p["refl"].capitalize(), text)
    text = re.sub(r"\byours\b", p["poss_pron"], text)
    text = re.sub(r"\bYours\b", p["poss_pron"].capitalize(), text)
    text = re.sub(r"\byour\b", p["poss"], text)
    text = re.sub(r"\bYour\b", p["poss"].capitalize(), text)

    # Object form: 'you' immediately after specific verbs.
    # Includes present, past, and -ing forms for common transitive verbs.
    object_verbs = (
        r"asks?|asked|asking|presses?|pressed|pressing|"
        r"demands?|demanded|demanding|requests?|requested|requesting|"
        r"tells?|told|telling|shows?|showed|showing|"
        r"approaches?|approached|approaching|gives?|gave|giving|"
        r"brings?|brought|bringing|hands?|handed|handing|"
        r"warns?|warned|warning|investigates?|investigated|investigating|"
        r"walks?|walked|walking|leads?|led|leading|takes?|took|taking|"
        r"joins?|joined|joining|catches?|caught|catching|finds?|found|finding|"
        r"put|puts|putting|push|pushes|pushed|pushing|"
        r"confronts?|confronted|confronting|presents?|presented|presenting|"
        r"examines?|examined|examining|borrows?|borrowed|borrowing|"
        r"sees?|saw|seeing|notices?|noticed|noticing|observes?|observed|observing|"
        r"hears?|heard|hearing|sends?|sent|sending|moves?|moved|moving|"
        r"holds?|held|holding|watches?|watched|watching|"
        r"recognises?|recognised|recognising|recognizes?|recognized|recognizing|"
        r"trusts?|trusted|trusting|believes?|believed|believing|"
        r"expects?|expected|expecting|"
        r"contacts?|contacted|contacting|reaches?|reached|reaching|"
        r"introduces?|introduced|introducing|"
        r"mentions?|mentioned|mentioning|references?|referenced|referencing|"
        r"invites?|invited|inviting|corners?|cornered|cornering|"
        r"engages?|engaged|engaging|interrupts?|interrupted|interrupting|"
        r"questions?|questioned|questioning|strikes?|struck|striking|"
        r"helps?|helped|helping|assists?|assisted|assisting"
    )
    text = re.sub(
        rf"\b({object_verbs})\s+you\b",
        rf"\1 {obj}",
        text,
    )
    # Object form: 'you' after prepositions
    text = re.sub(
        r"\b(to|with|for|from|about|on|at|toward|towards|of|in|by|behind|near|around|past|than|under|over|alongside|after|before)\s+you\b",
        rf"\1 {obj}",
        text,
    )

    # 'you {auxiliary}' compounds — must precede the bare 'you' substitution
    aux_pairs = [
        ("are", "is"), ("were", "was"), ("have", "has"), ("had", "had"),
        ("do", "does"), ("did", "did"),
        ("don't", "doesn't"), ("didn't", "didn't"), ("haven't", "hasn't"),
        ("won't", "won't"), ("can't", "can't"), ("couldn't", "couldn't"),
        ("can", "can"), ("could", "could"), ("will", "will"), ("would", "would"),
        ("should", "should"), ("must", "must"), ("may", "may"), ("might", "might"),
        ("aren't", "isn't"), ("weren't", "wasn't"),
        ("shouldn't", "shouldn't"), ("wouldn't", "wouldn't"),
    ]
    for src, dst in aux_pairs:
        text = re.sub(rf"\byou {re.escape(src)}\b", f"{subj} {dst}", text)
        text = re.sub(rf"\bYou {re.escape(src)}\b", f"{Subj} {dst}", text)

    # 'you {bare-verb}' compounds — common present-tense verbs needing -s/-es
    # Order: more specific first, but since we're iterating over a flat list with
    # word-boundary matching, order doesn't actually matter much.
    verb_conjugations = {
        # -es endings (sibilant or consonant+y)
        "carry": "carries", "try": "tries", "rely": "relies", "deny": "denies",
        "watch": "watches", "approach": "approaches", "reach": "reaches",
        "go": "goes", "do": "does", "fix": "fixes", "wash": "washes",
        # -s endings (regular)
        "know": "knows", "say": "says", "see": "sees", "find": "finds",
        "describe": "describes", "wear": "wears", "stay": "stays",
        "notice": "notices", "speak": "speaks", "remember": "remembers",
        "feel": "feels", "talk": "talks", "ask": "asks", "tell": "tells",
        "want": "wants", "need": "needs", "share": "shares", "trust": "trusts",
        "come": "comes", "give": "gives", "take": "takes", "make": "makes",
        "get": "gets", "let": "lets", "send": "sends", "leave": "leaves",
        "show": "shows", "look": "looks", "hold": "holds", "live": "lives",
        "drink": "drinks", "eat": "eats", "wait": "waits", "appear": "appears",
        "seem": "seems", "think": "thinks", "believe": "believes",
        "understand": "understands", "perform": "performs", "open": "opens",
        "close": "closes", "move": "moves", "hear": "hears", "play": "plays",
        "set": "sets", "put": "puts", "expect": "expects", "spend": "spends",
        "build": "builds", "act": "acts", "react": "reacts", "respond": "responds",
        "follow": "follows", "lead": "leads", "answer": "answers",
        "reveal": "reveals", "deflect": "deflects", "work": "works",
        "drive": "drives", "agree": "agrees", "accept": "accepts",
        "exchange": "exchanges", "touch": "touches", "circulate": "circulates",
        "mingle": "mingles", "search": "searches",
        "begin": "begins", "end": "ends", "stop": "stops", "start": "starts",
        "manage": "manages", "handle": "handles", "produce": "produces",
        "arrive": "arrives", "enter": "enters", "exit": "exits",
        "wonder": "wonders", "decide": "decides", "choose": "chooses",
        "consider": "considers", "panic": "panics", "deny": "denies",
        "concede": "concedes", "redirect": "redirects", "retreat": "retreats",
        "watch": "watches", "drift": "drifts", "lift": "lifts",
        "fail": "fails", "win": "wins", "lose": "loses",
        "frame": "frames", "name": "names", "claim": "claims",
        "imply": "implies", "explain": "explains", "address": "addresses",
        "miss": "misses", "catch": "catches", "fall": "falls",
        "rise": "rises", "stand": "stands", "sit": "sits", "lie": "lies",
        "stay": "stays", "remain": "remains", "continue": "continues",
        "carry": "carries", "wear": "wears", "bear": "bears",
        "meet": "meets", "pass": "passes", "return": "returns",
        "depart": "departs", "withdraw": "withdraws",
        "discover": "discovers", "realize": "realizes", "recognize": "recognizes",
        "recognise": "recognises", "realise": "realises",
        "intend": "intends", "plan": "plans", "prefer": "prefers",
        "regret": "regrets", "hope": "hopes", "fear": "fears",
        "wish": "wishes", "love": "loves", "hate": "hates",
        "respect": "respects", "doubt": "doubts",
        "suspect": "suspects", "assume": "assumes", "presume": "presumes",
        "mention": "mentions", "reference": "references", "cite": "cites",
        "describe": "describes", "explain": "explains",
        "fray": "frays", "crack": "cracks", "break": "breaks",
        "hold": "holds", "carry": "carries", "wait": "waits",
        "engage": "engages", "decline": "declines", "refuse": "refuses",
        "agree": "agrees", "keep": "keeps", "leave": "leaves",
        "raise": "raises", "lower": "lowers", "drop": "drops",
        "lift": "lifts", "carry": "carries", "transfer": "transfers",
        "pass": "passes", "deliver": "delivers", "receive": "receives",
        "accept": "accepts", "produce": "produces", "create": "creates",
        "destroy": "destroys", "ruin": "ruins", "save": "saves",
        "rescue": "rescues", "protect": "protects", "defend": "defends",
        "attack": "attacks", "fight": "fights", "argue": "argues",
        "discuss": "discusses", "debate": "debates",
        "complete": "completes", "finish": "finishes", "abandon": "abandons",
        "begin": "begins", "start": "starts", "stop": "stops", "halt": "halts",
        "lay": "lays", "lie": "lies",
    }
    for src, dst in verb_conjugations.items():
        text = re.sub(rf"\byou {re.escape(src)}\b", f"{subj} {dst}", text)
        text = re.sub(rf"\bYou {re.escape(src)}\b", f"{Subj} {dst}", text)

    # Whatever 'you' remains — likely past tense or unconjugated form — substitute
    # to subject pronoun. Past-tense verbs are invariant for he/she so this is safe.
    text = re.sub(r"\byou\b", subj, text)
    text = re.sub(r"\bYou\b", Subj, text)

    # Final post-pass: catch '{subj} {adverb} {verb}' patterns where the bare verb
    # didn't get conjugated because of the intervening adverb. Limited adverb list
    # for safety.
    adverbs = r"(now|still|just|barely|hardly|never|always|sometimes|usually|already|finally|recently|often|rarely|occasionally|frequently)"
    for src, dst in verb_conjugations.items():
        text = re.sub(
            rf"\b({subj}|{Subj}) {adverbs} {re.escape(src)}\b",
            rf"\1 \2 {dst}",
            text,
        )

    # Restore 'thank-you' literals
    text = text.replace("THANKYOU_LITERAL_CAP", "Thank-you")
    text = text.replace("THANKYOU_LITERAL", "thank-you")

    return text


def imperative_trigger(trigger: str, character: str) -> str:
    """Turn 'the investigator asks [whether|you to|...] X' into a clean prompt
    directed at the investigator: 'Ask [character] [whether|to] X'."""
    t = trigger.strip()

    # Strip the leading "the investigator [verb]" (capture verb to preserve register)
    verb = "confront"
    m = re.match(
        r"^[Tt]he investigator\s+"
        r"(asks|presses|demands|requests|tells|shows|walks|leads|takes|joins|"
        r"catches|finds|pushes|brings|hands|approaches|warns|investigates|"
        r"confronts|presents|examines|borrows|sees|notices|observes|asks)"
        r"\s+",
        t,
    )
    if m:
        verb_map = {
            "asks": "ask", "presses": "press", "demands": "demand",
            "requests": "request", "tells": "tell", "shows": "show",
            "walks": "walk", "leads": "lead", "takes": "take",
            "joins": "join", "catches": "catch", "finds": "find",
            "pushes": "push", "brings": "bring", "hands": "hand",
            "approaches": "approach", "warns": "warn",
            "investigates": "investigate", "confronts": "confront",
            "presents": "present", "examines": "examine",
            "borrows": "borrow", "sees": "see", "notices": "notice",
            "observes": "observe",
        }
        verb = verb_map[m.group(1)]
        t = t[m.end():]
        # If the next word is "you" (the holder, in object position), strip it —
        # we'll re-introduce the holder as the named direct object.
        t = re.sub(r"^you\b\s*", "", t)
    else:
        # Forms like "if asked, ..." or no leading 'the investigator'
        t = re.sub(r"^[Ii]f asked,?\s*", "", t)

    # Substitute remaining holder pronouns
    t = substitute_holder_pronouns(t, character)

    # Lowercase the first character of the remainder so it flows after "Ask Adrian"
    if t:
        t = t[0].lower() + t[1:]

    return f"**Approach:** {verb.capitalize()} {character} {t}"


# ----- Character card transformation -----

def parse_packet_card(block: str) -> dict | None:
    """Parse a `### Card N — Title` block from a packet into structured fields."""
    title_m = re.match(r"### Card (\d+) — ([^\n]+)", block)
    if not title_m:
        return None
    num = title_m.group(1)
    title = title_m.group(2).strip()

    type_m = re.search(r"\*\*Type:\*\* ([^\n]+)", block)
    card_type = type_m.group(1).strip() if type_m else ""

    threshold_m = re.search(
        r"\*\*Threshold:\*\* (.+?)(?=\n\n\*\*|\Z)", block, re.DOTALL
    )
    threshold = threshold_m.group(1).strip() if threshold_m else None

    pre_m = re.search(
        r"\*\*Pre-threshold:\*\* (.+?)(?=\n\n\*\*|\Z)", block, re.DOTALL
    )
    pre_threshold = pre_m.group(1).strip() if pre_m else None

    trigger_m = re.search(
        r"\*\*(?:Post-threshold reveal — )?Trigger topic:\*\* (.+?)(?=\n\n\*\*|\Z)",
        block,
        re.DOTALL,
    )
    trigger = trigger_m.group(1).strip() if trigger_m else None

    framing_m = re.search(r"\*\*Framing:\*\* (.+?)(?=\n\n|\n---|\Z)", block, re.DOTALL)
    framing = framing_m.group(1).strip() if framing_m else None

    return {
        "num": num,
        "title": title,
        "type": card_type,
        "threshold": threshold,
        "pre_threshold": pre_threshold,
        "trigger": trigger,
        "framing": framing,
        "body": block,
    }


def extract_observable_body(block: str) -> str:
    """Pull the observation content out of an Observable card body.

    Observable cards have content like:
      'If the investigator approaches you, they will notice:
       - bullet
       - bullet
       The character handles this with: "..."
    """
    body = re.sub(r"^### Card \d+ — [^\n]+\n", "", block)
    body = re.sub(r"^\*\*Type:\*\* [^\n]+\n+", "", body)
    body = re.sub(r"\*\*Type:\*\* [^\n]+\n+", "", body)
    body = body.strip()
    body = re.sub(r"\n*---\s*$", "", body)
    return body.strip()


def is_elicited(card_type: str) -> bool:
    return "elicited" in card_type.lower()


def is_threshold(parsed: dict) -> bool:
    return parsed.get("threshold") is not None or "threshold-gated" in parsed.get("type", "").lower()


def make_character_investigator_card(parsed: dict, character: str) -> str:
    """Build the investigator-perspective card for a character-held clue."""
    out: list[str] = []
    type_label = "Elicited" if is_elicited(parsed["type"]) else "Observable"
    if is_threshold(parsed):
        type_label += " · threshold-gated"

    # Title: convert holder-second-person references in the card title.
    title = substitute_holder_pronouns(parsed["title"], character)

    out.append(f"#### {character} — Card {parsed['num']}: {title}")
    out.append("")
    out.append(f"**{type_label}** · *spend 1 AP to investigate {character}*")
    out.append("")

    if is_elicited(parsed["type"]):
        # Elicited: prompt + framing direction; no content
        if parsed["trigger"]:
            out.append(imperative_trigger(parsed["trigger"], character))
            out.append("")
        else:
            out.append(f"**Approach:** open a conversation with {character} on the topic this card concerns.")
            out.append("")

        p = PRONOUNS.get(character, {"subj": "they", "obj": "them", "poss": "their"})
        if is_threshold(parsed):
            out.append(
                f"If {character}'s threshold has fired, {p['subj']} will surface what {p['subj']} has been carrying. "
                f"If not, {p['subj']} will deflect — and the deflection itself is information."
            )
        else:
            out.append(f"{character} will answer truthfully.")

        if parsed["framing"]:
            framing = substitute_holder_pronouns(parsed["framing"], character)
            out.append("")
            out.append(f"*Watch for: {framing}*")

    else:
        # Observable: include the observation; if there's a roleplay note, surface it as setup.
        body = extract_observable_body(parsed["body"])
        cleaned = body
        # Strip threshold/trigger structure (private to holder)
        cleaned = re.sub(r"\*\*Threshold:\*\* .+?(?=\n\n\*\*|\Z)", "", cleaned, flags=re.DOTALL)
        cleaned = re.sub(r"\*\*Pre-threshold:\*\* .+?(?=\n\n\*\*|\Z)", "", cleaned, flags=re.DOTALL)
        cleaned = re.sub(
            r"\*\*(?:Post-threshold reveal — )?Trigger topic:\*\* .+?(?=\n\n\*\*|\Z)",
            "",
            cleaned,
            flags=re.DOTALL,
        )
        cleaned = re.sub(r"\*\*You must reveal:\*\* .+?(?=\n\n\*\*|\Z)", "", cleaned, flags=re.DOTALL)
        # Convert holder-second-person references throughout
        cleaned = substitute_holder_pronouns(cleaned, character)
        # Reframe the framing note as a "How they'll respond" line
        cleaned = re.sub(
            r"\*\*Framing:\*\* (.+?)(?=\n\n|\Z)",
            lambda m: f"*If pushed, {character} will respond: {m.group(1).strip()}*",
            cleaned,
            flags=re.DOTALL,
        )
        cleaned = re.sub(r"\n{3,}", "\n\n", cleaned).strip()

        p_obs = PRONOUNS.get(character, {"subj": "they", "obj": "them", "poss": "their"})
        if is_threshold(parsed):
            out.append(
                f"*This card is threshold-gated. {character} surfaces its content only if {p_obs['poss']} "
                f"threshold has fired; otherwise {p_obs['subj']} holds the content back and the AP is spent.*"
            )
            out.append("")
            out.append("**If the threshold has fired, you observe:**")
            out.append("")
        else:
            out.append("**You observe:**")
            out.append("")

        out.append(cleaned)

    out.append("")
    out.append(f"*[Return this card to {character} when the conversation is done.]*")
    return "\n".join(out)


# ----- Location card transformation -----

def parse_location_cards(loc_text: str) -> list[dict]:
    """Walk locations.md and return [{location_label, num, title, access, body}, ...]."""
    out = []
    section_match = re.search(r"(## LOCATION 1.*?)(?=## DESIGN PRINCIPLES|\Z)", loc_text, re.DOTALL)
    if not section_match:
        return out
    section = section_match.group(1)

    current_loc = None
    current_loc_name = None
    blocks = re.split(r"^(## LOCATION [^\n]+|### Card \d+ — [^\n]+)$", section, flags=re.MULTILINE)
    # blocks alternates: [pre, header, body, header, body, ...]
    for i in range(1, len(blocks), 2):
        header = blocks[i].strip()
        body = blocks[i + 1] if i + 1 < len(blocks) else ""
        if header.startswith("## LOCATION"):
            m = re.match(r"## (LOCATION \d+) — (.+)", header)
            if m:
                current_loc = m.group(1)
                current_loc_name = m.group(2).strip().rstrip("*").strip()
            continue
        # Card heading
        m = re.match(r"### Card (\d+) — (.+)", header)
        if not m:
            continue
        card_num = m.group(1)
        card_title = m.group(2).strip()

        # Strip cross-references at the end (those belong with the location header, not per-card)
        body_text = re.sub(r"\n\*\*Cross-references:\*\*.*?(?=\Z|\n##|\n###)", "", body, flags=re.DOTALL).strip()

        access_m = re.search(r"\*\*Access:\*\* ([^\n]+)", body_text)
        access = access_m.group(1).strip() if access_m else "Any"

        # Body without the access line
        body_clean = re.sub(r"\*\*Access:\*\* [^\n]+\n+", "", body_text).strip()

        out.append(
            {
                "location_label": current_loc,
                "location_name": current_loc_name,
                "num": card_num,
                "title": card_title,
                "access": access,
                "body": body_clean,
            }
        )
    return out


def make_location_investigator_card(parsed: dict) -> str:
    """Build the investigator-perspective card for a location-held clue."""
    loc = parsed["location_label"]
    loc_name = parsed["location_name"]

    out: list[str] = []
    out.append(f"#### {loc} ({loc_name}) — Card {parsed['num']}: {parsed['title']}")
    out.append("")
    out.append(f"**Observable** · *spend 1 AP to investigate this location*")
    out.append(f"**Access required:** {parsed['access']}")
    out.append("")
    out.append("**You find:**")
    out.append("")
    out.append(parsed["body"])
    out.append("")
    out.append("*[Return this card to the GM when done.]*")
    return "\n".join(out)


# ----- Wiring -----

def extract_packet_cards_section(packet_path: Path) -> str | None:
    text = packet_path.read_text(encoding="utf-8")
    m = re.search(
        r"## Your cards \(player-held\)\n(.*?)(?=## Your Voluntary Disclosure)",
        text,
        re.DOTALL,
    )
    return m.group(1).strip() if m else None


def main() -> int:
    pieces: list[str] = []
    pieces.append("# Investigator Handout Cards")
    pieces.append("")
    pieces.append(
        "*The handout deck. Each card represents one investigation an investigator can perform — "
        "they spend an AP, take the relevant card from the holder (or the GM, for locations), play "
        "out the scene, then return the card. Cards are designed so the **investigator** has the prompt "
        "and what they perceive; the **holder** has the actual content in their character packet (for "
        "Elicited cards) and surfaces it through roleplay.*"
    )
    pieces.append("")
    pieces.append(
        "*For threshold-gated cards: the holder decides whether their threshold has fired. If it has, "
        "they surface the content; if not, they deflect. The investigator notices which response they "
        "got and reads the room accordingly.*"
    )
    pieces.append("")
    pieces.append("---")
    pieces.append("")
    pieces.append("## Part 1 — Character cards (held by characters)")
    pieces.append("")
    pieces.append(
        "*Each character holds these cards in their packet. When investigated, the investigator takes the "
        "matching handout card, the conversation plays out, and the investigator returns the card. For "
        "Elicited cards the holder surfaces the content from their packet; for Observable cards the "
        "investigator can read the content directly from the handout.*"
    )
    pieces.append("")

    for stem, character in sorted(CHARACTER_NAMES.items(), key=lambda x: x[1]):
        packet_path = PACKETS_DIR / f"{stem}.md"
        if not packet_path.exists():
            continue
        section = extract_packet_cards_section(packet_path)
        if not section:
            continue
        # Substitute (defensive: packets should already be clean post-substitution pass)
        section = substitute_working_titles(section)

        pieces.append(f"### {character}")
        pieces.append("")

        # Skip the boilerplate intro
        section = re.sub(r"^.*?(?=### Card \d+)", "", section, count=1, flags=re.DOTALL)
        # Split into blocks
        for block in re.split(r"(?=### Card \d+ )", section):
            block = block.strip()
            if not block.startswith("### Card"):
                continue
            parsed = parse_packet_card(block)
            if not parsed:
                continue
            card_md = make_character_investigator_card(parsed, character)
            pieces.append(f'<div class="card" markdown="1">')
            pieces.append("")
            pieces.append(card_md)
            pieces.append("")
            pieces.append("</div>")
            pieces.append("")

    pieces.append("---")
    pieces.append("")
    pieces.append("## Part 2 — Location cards (held by the GM)")
    pieces.append("")
    pieces.append(
        "*The GM holds these cards. When an investigator spends an AP to investigate a location, the "
        "GM hands them the next undrawn card; the investigator reads it, returns it. Locations do not "
        "act; the cards are pure observation.*"
    )
    pieces.append("")

    loc_text = LOCATIONS.read_text(encoding="utf-8")
    loc_text = substitute_working_titles(loc_text)
    location_cards = parse_location_cards(loc_text)

    current_loc_label: str | None = None
    for parsed in location_cards:
        if parsed["location_label"] != current_loc_label:
            pieces.append(f"### {parsed['location_label']} — {parsed['location_name']}")
            pieces.append("")
            current_loc_label = parsed["location_label"]
        card_md = make_location_investigator_card(parsed)
        pieces.append('<div class="card" markdown="1">')
        pieces.append("")
        pieces.append(card_md)
        pieces.append("")
        pieces.append("</div>")
        pieces.append("")

    OUTPUT.write_text("\n".join(pieces) + "\n", encoding="utf-8")
    print(f"Wrote {OUTPUT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
