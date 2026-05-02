# The Unveiling — Project Reference

*Project-specific context for the murder mystery game. Plot, characters, mechanics, document map, work in progress, and open questions. Expected to evolve as design decisions are made — update as needed.*

*Behavioural guidance for Claude lives in [CLAUDE.md](CLAUDE.md).*

---

## PROJECT OVERVIEW

**The Unveiling** is a one-shot murder mystery party for 16 players (14 core solvers + 2 optional), running approximately 3.5–4 hours including debrief.

**Design philosophy:** Nordic LARP — secrets exist to be revealed, not hoarded. Characters' goals and players' goals are not the same thing.

**Primary dimension:** Logical Deduction — a clean, airtight solution with a definitive chain of reasoning
**Secondary dimensions:** Emotional Roleplay + Timeline Reconstruction

**The crime:** A philanthropist was murdered before a formal ball at a prestigious museum. Tonight is the cover-up.

**The murderer:** THE PROTECTOR (Rose's character)

**What the victim was hiding:** The embezzlement AND the Crestline family origins (both required for full resolution at vote)

---

## DOCUMENT STRUCTURE

```
/docs/
  story_bible.md          — World, plot, four threads, victim, murder, embezzlement scheme, memorial artifact
  information_web.md      — Cross-character views: thread resolution paths, key interactions, timeline narrative, locked design decisions
  locations.md            — Formal location decks: 5 locations × 3-7 Observable clue cards each, with access tiers and cross-pointers
  gm_run_sheet.md         — Operational run sheet: chronological walkthrough of the evening, designed beats, threshold quick-reference, pacing diagnostics, safety protocols
  casting.md              — Player assignments, post-casting briefings, safety tools, real-life relationship considerations
  characters/             — One file per character (GM-side): entry, knowledge, threshold, deck cards, key relationships

  production/             — Player-facing artifacts, ready for printing/distribution
    packets/              — One per character, sealed for distribution (16 packets + _template.md)
    props/                — 8 prop documents (cipher fragments, lineage chart, Edward's letter/notebook, registration, calendar release)
    pdfs/                 — All player-facing + GM-side docs rendered to PDF
      packets/  props/  cards/  reference/  gm/
    player_intro.md             — Shared rules + safety handout
    master_roleplay_prompts.md  — Phase 1 mingling reference (one page, all 16 character hooks)
    cast_list.md                — Name-only player-to-character mapping
    all_cards_reference.md      — Every clue card (character + location), scissor-friendly print format
    pre_game_briefings.md       — GM scripts for private check-ins with emotionally-loaded roles
    gm_timeline_cheatsheet.md   — Chronological one-page reference of all 16 character timelines
    gm_cue_cards.md             — Exact phrasing for designed beats and phase transitions
    prop_list.md                — Sourcing reference (largely superseded by printable props/)

/scripts/                 — Build pipeline
  md_to_pdf.py            — Convert all production markdown to styled PDFs via Edge headless
  build_all_cards.py      — Extract character + location cards into the all-cards reference
  substitute_working_titles.py — One-shot substitution of GM-side role labels with character names

/working-notes/
  game_notes.md           — Locked mechanics, design guardrails, puzzle design principles, production constraints
  conversation_history.md — Chronological design decision log

/reference/
  twistnturn_blogs.md                    — Jubensha design philosophy (Twist n Turn Studios)
  mystery_design_research.md             — Mystery writing, parlor LARP, clue design research
  reference_perplexity_vanishing_venus.md — Earlier AI brainstorm (reference only)
  reference_copilot_museum_heist.md       — Earlier AI brainstorm (reference only)
```

**For character-specific work:** read the relevant file in `docs/characters/` first — it's the single source of truth for that character. For location-based investigation, read `docs/locations.md`. For cross-cutting questions (plot, threads, threshold dependencies), read `docs/story_bible.md` and `docs/information_web.md`. For mechanics questions, read `working-notes/game_notes.md`.

---

## WORKFLOW TOOLING

Slash commands (in `.claude/commands/`):
- `/start` — pull latest, skim recent commits and README, brief on where we left off
- `/wrap` — summarize this session's decisions, update README, commit, push
- `/check-drift` — audit canonical docs for inconsistencies, three-clue violations, threshold reachability, timeline conflicts (delegates to a thorough Explore agent)

Skills (in `.claude/skills/`, auto-trigger on relevant tasks):
- `character-writing` — entries, packets, threshold authoring
- `clue-card-design` — deck cards (evidential, surface→deep, three-clue positioning)
- `information-graph` — Mermaid diagrams and matrices for revelation paths, knowledge maps, threshold dependencies

All synced via git so both devices share them.

---

## THE FOUR PLOT THREADS

### Thread One — Institutional Conspiracy (Broad)
The archaeologist (THE FRAUDSTER) built their reputation on fraudulent artifact finds. The victim discovered the fraud and used it as leverage, compounding the deception over years. The museum's financial dependency created a power imbalance the victim exploited.

### Thread Two — The Family Secret (Narrow)
Two business partners — the Ashford Ancestor and the Crestline Ancestor — worked under the Crestline Grandfather's patronage. The grandfather bequeathed everything to the Ashford Ancestor. The Crestline Ancestor faked the Ashford Ancestor's death to steal the inheritance. The museum's founding legacy belongs to the Ashford line. This truth is encoded in a memorial object's inscription and a falsified death record.

### Thread Three — The Killer's Story
THE PROTECTOR killed the victim to protect THE FRAUDSTER (her partner) from consequences. She has a buried violent past. She previously killed an Ashford-aligned whistleblower on behalf of the Crestline family. The same poison method implicates THE CHEMIST. The ball was chosen as cover — operational planning, not opportunity.

### Thread Four — The Board Conspiracy
The victim ran an embezzlement scheme. THE INSTIGATOR and THE SECOND BOARD MEMBER were knowing participants; THE STEWARD was reluctant. The victim distributed funds through unwitting recipients (THE ANCHOR, THE THIEF, THE CLAIMANT, THE RESEARCHER). THE INSTIGATOR arranged the Thief's diversion to cover an office break-in. THE WITNESS was the accomplice. The board members want incompatible things: recovery vs. burial.

---

## THE SIXTEEN WORKING CHARACTER NAMES

| Working Name | Role | Thread |
|---|---|---|
| THE CLAIMANT | Ashford representative | Family |
| THE HEIR | Crestline representative | Family |
| THE PARTNER | Crestline loyalist | Family |
| THE PROTECTOR | The killer | Killer's story |
| THE FRAUDSTER | The archaeologist | Institutional |
| THE CHEMIST | Museum staff | Institutional |
| THE RESEARCHER | Museum researcher | Institutional / Family bridge |
| THE STEWARD | Museum board member | Board / Institutional |
| THE INSTIGATOR | Board conspirator | Board |
| THE SECOND BOARD MEMBER | Board conspirator | Board |
| THE PROTÉGÉ | Victim's mentee | Victim's inner circle |
| THE REPORTER | Journalist | Connective tissue |
| THE THIEF | The decoy | Board (unwitting) |
| THE WITNESS | Drunkard / accomplice | Board / Timeline |
| THE LATECOMER | Intended to kill | Family (Ashford sympathizer) |
| THE ANCHOR | Puzzle anchor | Cipher / Board fragment |

---

## LOCKED MECHANICS

### Investigation
- Two-phase economy: Phase 1 (first 30 min) = free Roleplay-Hook mingling; Phase 2 = 1 AP per 30 min, 4 APs per player total
- Role-based access tiers: staff (back areas), board (financial records), guests (public spaces)
- Each character has a Free Hook (Phase 1 public) + 2-4 paid deck cards ordered surface → deep
- Each location has its own Observable-only deck (3-7 cards)
- Card types: Observable (immediate reveal) / Elicited (structured conversation, must answer truthfully)
- Threshold-gated cards: AP spent pre-threshold; content held until trigger fires

### Hot Seat
- Each player gets 1 Hot Seat call across the entire game; each character may receive at most 2
- 3 minutes of open questioning; targeted character must answer truthfully (no Refusals)
- Can fire social-pressure-gated thresholds; cannot fire hard-evidence-only thresholds
- Voluntary Disclosure: one labeled card per packet, real information surfaced on player's own terms

### Information Handling
- Restricted information = character psychology, never rules
- Every restricted piece has: concealment motivation + disclosure motivation
- Player test: can you explain in character why you're silent?

### Vote (End of Game)
Two simultaneous secret ballots:
1. WHO IS THE MURDERER?
2. WHAT WAS THE VICTIM HIDING? (both embezzlement AND Crestline family origins for full credit)

---

## PRODUCTION CONSTRAINTS

- Primary fabrication: paper printer (documents, records, clue cards, correspondence)
- Secondary fabrication: 3D printing for physical props
- Aesthetic: museum-appropriate, aged paper treatment, period-consistent design
- Avoid: complex assembly, fragile items, non-replaceable props
- UV light prop: primary physical evidence mechanic for poison residue

---

## CURRENT STATE — production-ready

**Design frozen, packets distributed.** All 16 character packets generated, audited, and sent to players. The remaining work is GM-side preparation and venue logistics.

**Player-facing artifacts (all in `/docs/production/`):**
- 16 character packets (`packets/*.md`) — sealed for distribution, names substituted throughout, metainfo leaks pruned, scissor-friendly card formatting
- Player intro handout (`player_intro.md`) — rules, safety tools, two-phase economy
- Master Roleplay Prompts table (`master_roleplay_prompts.md`) — Phase 1 mingling reference
- Name-only cast list (`cast_list.md`)
- All-cards reference (`all_cards_reference.md`) — every character + location card in one printable, scissor-cuttable document
- 8 prop documents (`props/`) — Beatrice's transaction log, Rachel's whistleblower list, Felix's research paper, Albie's lineage chart, Edward's letter to Marcus, Edward's notebook, Aldridge registration, calendar/correspondence release

**GM-side artifacts:**
- Pre-game briefing scripts (`production/pre_game_briefings.md`) — private check-in scripts for the 10 emotionally-loaded roles
- Timeline cheat-sheet (`production/gm_timeline_cheatsheet.md`) — chronological reference for who is where when
- Cue cards (`production/gm_cue_cards.md`) — exact phrasing for the designed beats and phase transitions
- Run sheet (`docs/gm_run_sheet.md`) — operational walkthrough
- Locations + character files + story bible + information web (all GM reference)

**PDF pipeline:** `python scripts/md_to_pdf.py` regenerates every PDF in `docs/production/pdfs/{packets,props,cards,reference,gm}/`. Re-run any time markdown sources change.

---

## WHAT REMAINS — operational only

- [ ] Print all PDFs at appropriate quantities (one per player for packets, room copies for handouts)
- [ ] Print test on one PDF first to verify margins/page-breaks/typography on your printer
- [ ] Print and cut AP tokens, Hot Seat tokens, prop replacement cards (user is replacing physical props with printout cards)
- [ ] Run pre-game briefing conversations with Chloe, Michelle, Rose (and the rest of the list per `pre_game_briefings.md`)
- [ ] Stage the venue: forced-lock office door, chemical storage cabinet, framed founding photograph in east corridor, centrepiece display with replica, body in small reading room, sealed prop documents at their respective locations
- [ ] Day-of: distribute packets, walk through rules + safety briefing, set the scene, cue the start of Phase 1

**Design state (locked):** all character names, the museum + foundation names, the locket inscription year (1887), the cipher (Aldridge & Co. → Helen Ashby), AP economy (4 per player), the Thief's cover, the run sheet, all 16 packets, the prop documents, the cards reference. Nothing in the design layer requires further decision.

---

## SAFETY NOTES

Full briefing in [`docs/casting.md`](docs/casting.md). Summary:

- Rose (Protector) and Simone (Fraudster) dating IRL — Rose's character killed for Simone's. Private briefing with Rose required before packets are sent.
- Anton (Witness) and Shivani (Anchor) dating IRL — lower stakes, no special handling needed.
- Safety tools to implement: X-card or equivalent, open door rule, content warnings with packets, pre-game briefing, post-game debrief.
