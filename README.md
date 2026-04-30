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
  locations.md            — Formal location decks: 5 locations × 3-6 Observable clue cards each, with access tiers and cross-pointers
  gm_run_sheet.md         — Operational run sheet: chronological walkthrough of the evening, designed beats, threshold quick-reference, pacing diagnostics, safety protocols
  casting.md              — Player assignments, post-casting briefings, safety tools, real-life relationship considerations
  characters/             — One file per character: entry, knowledge, threshold, deck cards, key relationships
    claimant.md           heir.md                  partner.md
    protector.md          fraudster.md             chemist.md
    researcher.md         steward.md               instigator.md
    second-board-member.md protege.md              reporter.md
    thief.md              witness.md               latecomer.md
    anchor.md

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

## CURRENT WORK IN PROGRESS

**Deck audit — drafted for all 16 characters.** Per-character decks live in each file's `## Deck` section in [`docs/characters/`](docs/characters/). Pending review: full review pass over recently drafted decks (Partner, Fraudster, Researcher, Reporter, Protector, Protégé, Thief, Witness, Latecomer, Anchor), with revisions as needed.

**Free Hook + paid deck structure (locked).** Each character has a Free Hook (Phase 1 public knowledge — published on the master Roleplay Prompts table) plus 2-4 paid deck cards. Each location has its own deck of 3-6 Observable cards. See [`working-notes/game_notes.md`](working-notes/game_notes.md) for the two-phase economy and [`docs/locations.md`](docs/locations.md) for location decks.

**Card type balance (with locations counted):** roughly 57% Observable / 40% Elicited / 3% mixed across all character + location decks. Character decks lean Elicited (memories, expertise, confessions); location decks are entirely Observable (paper trails, physical evidence). Paper-trail content lives at locations where possible; characters carry the things only they can give.

**Completed (Free Hook + 4 paid cards):**
- [Claimant](docs/characters/claimant.md): Hook = visible photograph; Cards 1-4 cover photograph contents/match, victim's oblique warning, prior correspondence, full Ashford story (threshold-gated).
- [Steward](docs/characters/steward.md): Hook = senior host performing institutional welcome. Cards 1-4: eyewitness observation of THE PROTECTOR pre-event, institutional knowledge of funding/suppressed research, willful-ignorance admission (threshold 1), embezzlement-participation + leverage-building (threshold 2).

**Completed (Free Hook + 3 paid cards):**
- [Heir](docs/characters/heir.md): Hook = founding photograph behavior. Cards 1-3: locket, grandmother + inscription, vague recognition of THE PROTECTOR.
- [Reporter](docs/characters/reporter.md): Hook = notebook. Cards 1-3: whistleblower connection, broad contents, threshold-gated release of evidence placing THE PROTECTOR at previous murder.
- [Chemist](docs/characters/chemist.md): Hook = museum staff lanyard + UV penlight visible. Cards 1-3: quiet investigation of workplace anomaly, domain expertise, previous-murder participation (threshold-gated, pivotal Thread One reveal).
- [Researcher](docs/characters/researcher.md): Hook = research folio + body discovery. Cards 1-3: finding the body, suppressed paper + provenance, compromised funding (threshold-gated).
- [Fraudster](docs/characters/fraudster.md): Hook = celebrated guest visibly preoccupied. Cards 1-3: replica identification, suspicion of THE PROTECTOR's past, fraud + network confession (threshold-gated).
- [Partner](docs/characters/partner.md): Hook = shadowing the Heir, formal old-guard demeanor. Cards 1-3: old service to Crestlines, knowledge of theft commission tonight, family history disclosure (threshold-gated).

**Completed (Free Hook + 2 paid cards):**
- [Instigator](docs/characters/instigator.md): Hook = concerned board member with oddly specific questions. Cards 1-2: distributed observation of paper-trail-style questioning, break-in/commission confession (threshold-gated). Paper trail moved to Location 5.
- [Second Board Member](docs/characters/second-board-member.md): Hook = visibly close to Protégé, fatherly/maternal concern. Cards 1-2: distributed observation of steering Protégé, arrangement + burial confession (threshold-gated). Paper trail moved to Location 5.

**Newly drafted (pending review):**
- [Protector](docs/characters/protector.md): Hook = early arrival, composed self-contained presence. Cards 1-4: pre-event arrival gap (distributed observation), anomalous staff access (paper trail), UV residue on her person (threshold-gated, smoking gun), confession (threshold-gated, deepest).
- [Protégé](docs/characters/protege.md): Hook = visibly grieving, often near SBM. Cards 1-3: last conversation with victim, victim's confidences, discovering SBM relationship was compromised (threshold-gated).
- [Thief](docs/characters/thief.md): Hook = out-of-place at black-tie event, gloves on too long. Cards 1-3: UV residue on gloves (Observable), theft confession + original's location (threshold-gated), Instigator commission (deeper threshold).
- [Witness](docs/characters/witness.md): Hook = visibly drunk, near Instigator. Cards 1-3: memory gap, pocketed document (Observable), break-in confession (threshold-gated).
- [Latecomer](docs/characters/latecomer.md): Hook = unsocial, watchful, asking about victim. Cards 1-3: distributed observation of asking, time-of-death anchor (threshold-gated), intent + Ashford sympathy (threshold-gated).
- [Anchor](docs/characters/anchor.md): Hook = observed in private last conversation with victim. Cards 1-3: the file the victim transferred (Observable), physical asset paper trail (Observable), choice between Reporter and Researcher (threshold-gated, player agency moment).

**Locations:**
- [`docs/locations.md`](docs/locations.md): 5 locations × 3-6 cards each. Locations 1-5 fully drafted with access tiers and cross-pointers. ~22 Observable cards.

---

## WHAT STILL NEEDS TO BE DESIGNED

- [ ] Review pass over the 10 character decks drafted in this session (Partner, Fraudster, Researcher, Reporter, Protector, Protégé, Thief, Witness, Latecomer, Anchor) plus consistency check across all 16
- [ ] All character names (victim, 16 solvers, ancestors — William is locked as Ashford first name; surname + everyone else placeholder)
- [ ] **Placeholder-replacement pass for clue cards:** character names are now locked (see [`docs/story_bible.md`](docs/story_bible.md) CHARACTER NAMES section). Clue card text and packet content still uses `THE PROTECTOR` style throughout the GM-side files; this needs to be replaced with actual names when generating player-facing packets.
- [x] ~~Museum and foundation name~~ — locked: The Crestline Museum / The Crestline Foundation
- [ ] Physical form of memorial artifact
- [x] ~~Locket inscription year (Heir Card 3)~~ — locked: 1887 (William's actual death 1908; falsified death 1882)
- [x] ~~Cipher design — business name encoded, owner identity discovered through play~~ — locked: Aldridge & Co., owner = THE STEWARD
- [x] ~~Precise action point counts per player~~ — locked: 4 APs per player, 1 per 30-min Phase 2 window, accumulating
- [x] ~~Thief's cover story~~ — locked: freelance auction-house specialist / fine-art appraiser, board-member professional contact
- [ ] Performer character designs (2 slots)
- [ ] Safety tool specifics (see [`docs/casting.md`](docs/casting.md) for the safety framework)
- [x] ~~Game run sheet / GM guide~~ — drafted: see [`docs/gm_run_sheet.md`](docs/gm_run_sheet.md)
- [ ] Individual player-facing packets (distinct from the GM-side character files)
- [ ] Prop list and production plan
- [ ] Invitation and player briefing materials

---

## SAFETY NOTES

Full briefing in [`docs/casting.md`](docs/casting.md). Summary:

- Rose (Protector) and Simone (Fraudster) dating IRL — Rose's character killed for Simone's. Private briefing with Rose required before packets are sent.
- Anton (Witness) and Shivani (Anchor) dating IRL — lower stakes, no special handling needed.
- Safety tools to implement: X-card or equivalent, open door rule, content warnings with packets, pre-game briefing, post-game debrief.
