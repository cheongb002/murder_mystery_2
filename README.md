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
  story_bible.md          — Canonical world, plot, and all 16 character entries
  information_web.md      — Character knowledge matrix, revelation paths, clue redundancy, timeline locations

/working-notes/
  game_notes.md           — Locked mechanics, casting notes, safety tools, puzzle principles
  conversation_history.md — Full design decision log from the original conversation

/reference/
  twistnturn_blogs.md                    — Jubensha design philosophy (Twist n Turn Studios)
  mystery_design_research.md             — Mystery writing, parlor LARP, clue design research
  reference_perplexity_vanishing_venus.md — Earlier AI brainstorm (reference only)
  reference_copilot_museum_heist.md       — Earlier AI brainstorm (reference only)
```

**Always read `story_bible.md` and `information_web.md` before making any design decisions.** These are the canonical documents. `game_notes.md` contains locked mechanics. `conversation_history.md` contains the full arc of decisions.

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
- Action points (finite) spent to investigate locations or characters
- Role-based access tiers: staff (back areas), board (financial records), guests (public spaces)
- Each character has a dedicated clue deck ordered surface → deep
- Drawing a card: first unrevealed card not yet drawn by that player
- Multiple players can hold the same card
- Cards publicly revealed (irrefutable) OR verbally repeated (can be doubted/lied)
- Investigated character does NOT know what was drawn
- Exhausted deck: player notified, no action point spent

### Hot Seat
- Any player can call a Hot Seat on any character
- 3 minutes of open questioning
- Options: answer / invoke Refusal (2 per player) / offer Voluntary Disclosure
- Declining costs one Refusal — visible social choice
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

**Deck audit** — working through each character's clue deck card by card.

**Completed:**
- Claimant: 4 cards locked (family photograph, victim's warning, original correspondence, Ashford family history)

**In progress:**
- Heir: Card 1 locked (founding photograph connection — observable, surface card). Cards 2-4 TBD.

**Principle established for Heir:**
Card 1 = they were observed spending time at the founding photograph, troubled by something in it. This opens roleplay naturally — "what's up with that photograph that's been troubling you?" — allowing the Heir to deliver exposition organically. The Heir's agenda is NOT exposed by Card 1.

**Remaining characters for deck audit:**
Partner, Protector, Fraudster, Chemist, Researcher, Steward, Instigator, Second Board Member, Protégé, Reporter, Thief, Witness, Latecomer, Anchor

---

## WHAT STILL NEEDS TO BE DESIGNED

- [ ] Deck audit — Cards 2-4 for all characters
- [ ] All character names (victim, 16 solvers, ancestors — Edmund/William are placeholders)
- [ ] Museum and foundation name
- [ ] Physical form of memorial artifact
- [ ] The specific fragment the Heir carries (locked room / name / date — not yet decided)
- [ ] Cipher design — what it looks like, how distributed, what the business name reveals
- [ ] Precise action point counts per player
- [ ] Witness's timeline placement (storage room visit deferred)
- [ ] Performer character designs (2 slots)
- [ ] Safety tool specifics
- [ ] Game run sheet / GM guide
- [ ] Individual character packets (the actual writing)
- [ ] Prop list and production plan
- [ ] Invitation and player briefing materials

---

## SAFETY NOTES

- Rose (The Protector) and Simone (The Fraudster) are dating IRL. Rose's character killed for her real-life partner's character. Simone's arc involves discovering this mid-game. Talk with Rose privately after casting is sent.
- Anton (The Witness) and Shivani (The Anchor) are dating IRL — lower stakes, no special handling needed.
- Safety tools to implement: X-card or equivalent, open door rule, content warnings with packets, pre-game briefing, post-game debrief.
