# Conversation History & Design Decision Log
*Summary of all major decisions made across the design conversation.*
*Use this to reconstruct context when continuing work in Claude Code.*

---

## PHASE 1 — INITIAL BRIEF

**Starting conditions:**
- GM with TTRPG background running a murder mystery party for ~14-18 close friends
- Previous game: Freeform Games pirate theme, 14 players
- Problems from last time: information hoarding, combat mechanics devolving into 1v1 battles, characters feeling irrelevant to main mystery

**Initial requests:**
- "Fancy" vibe for easy costuming
- More emphasis on mystery, puzzle solving, character roleplay
- Possibly incorporate a cipher or puzzle without becoming a 14-player escape room

---

## PHASE 2 — RESEARCH & REFERENCE GATHERING

**Documents collected:**
- Twist n Turn Studios blog archive (8 posts) — jubensha design philosophy, structure, player tips
- Mystery writing research — fair play rules, three-clue rule, red herring design, parlor LARP mechanics
- Previous AI brainstorm sessions (Perplexity "Vanishing Venus", Copilot museum heist) — kept as reference only

**Key design frameworks adopted:**
- Nordic LARP philosophy: secrets are fuel to be burned, not weapons to hoard
- Five-dimension jubensha framework: chose Logical Deduction (primary), Emotional Roleplay + Timeline Reconstruction (secondary)
- The Threshold Model: character behavior driven by cost-benefit calculation, not fixed roles
- The Iceberg Rule: write history not emotions; concrete details produce feeling
- Three-clue rule: every key conclusion needs three independent paths

---

## PHASE 3 — SETTING & PREMISE

**Setting decided:**
- Formal black-tie ball at a prestigious museum
- "Masquerade" as metaphor only — no literal masks or disguises (previous game had too many disguised characters, confusing with friends who know each other IRL)
- The Unveiling — an anniversary ball celebrating the victim's donation of an artifact collection
- Unmasking = characters' public personas cracking under pressure

**Central crime:**
- Murder committed BEFORE the ball; tonight is the cover-up
- The ball is the cover-up mechanism itself — establishes alibis, projects normalcy

---

## PHASE 4 — THE VICTIM

**Decided:**
- Male philanthropist
- Public image: generous, visionary, beloved
- Private reality: weaponized generosity as control and manipulation
- Operating method: never destroyed leverage, banked it — ongoing extraction more valuable than single detonation
- Was both predator AND prey — someone held leverage over him (never fully developed into a separate character; became the board conspiracy thread instead)
- In his final weeks: wrapping up, planning to hand off secrets and retire gracefully
- Contacted the Claimant before the ball with a vague promise — funded by embezzled money
- Final hour: three deliberate conversations (Claimant, Protégé, Anchor) — a man saying goodbye to threads he'd been holding

---

## PHASE 5 — THE FOUR PLOT THREADS

### Thread One — The Institutional Conspiracy (Broad)
- Renowned archaeologist (The Fraudster) built reputation on fraudulent artifact finds
- Victim discovered original fraud, used leverage to compound it
- Victim used museum seat to suppress research, hold authentication findings as private weapons
- Museum financially dependent on victim's donations — power imbalance bled into non-institutional life

### Thread Two — The Family Secret (Narrow)
**Original concept:** Victorian Jacob/Esau inheritance betrayal — rejected as too temporally distant
**Revised concept:** One generation back, two business partners/friends
- The Crestline Grandfather was a wealthy patron
- The Ashford Ancestor was the builder — scholar, collector, visionary whose talent created what became significant
- The Crestline Ancestor was the facilitator — social capital and family connection to patron
- Grandfather bequeathed EVERYTHING to the Ashford Ancestor, passing over his own grandson
- Crestline Ancestor, motivated by entitlement and jealousy, FAKED the Ashford Ancestor's death
- With rightful heir "dead," estate passed to Crestline family by default
- Ashford Ancestor survived, rebuilt elsewhere under different name, commissioned memorial piece
- The proof: provenance documentation + memorial inscription + falsified death record cross-referenced
- Present stakes: Crestlines hold museum wing, board seat, philanthropic identity — none of it legitimately theirs
- Ashfords carry inherited displacement without knowing its specific origin

**The memorial inscription (locked):**
*In memory of what was taken, not lost.*
*W. — chosen, rightful, erased.*
*That the truth may outlast the teller.*
*[Location placeholder], [Year placeholder]*

**Family names:** Crestline (prospering) / Ashford (diminished)
**Ancestor placeholders:** Edmund (Crestline) / William (Ashford)

### Thread Three — The Killer's Story
- The Fraudster's partner (The Protector) killed the victim
- Victim tried to leverage her through her love for the Fraudster
- Misjudged her: love made her more dangerous, not less
- She has a buried past — before wealth, made problems disappear
- Previous murder: killed an Ashford-aligned whistleblower on behalf of a Crestline family member (not present tonight — their child is The Heir)
- The Chemist participated in the previous murder — this is victim's leverage over them
- Same poison method used this time without Chemist's knowledge — indirectly implicates them
- Trigger: Fraudster approaching breaking point, about to confess
- She intervened — took away their agency without their knowledge
- Fraudster survived crisis without knowing why; something feels different
- Ball chosen deliberately as cover — operational planning, not opportunity
- The Protector is the most controlled person in the room

### Thread Four — The Board Conspiracy
- Victim designed and ran an embezzlement scheme from museum funds
- Two board members were knowing participants: The Instigator (wants to recover the money) and The Second Board Member (wants to bury everything)
- The Steward was a reluctant participant — drawn in gradually
- Victim distributed embezzled funds through arrangements that looked legitimate to recipients
- Four unwitting recipients: The Anchor (physical asset), The Thief (previous payment), The Claimant (promised generosity), The Researcher (grant funding)
- The Instigator arranged a diversion (commissioned The Thief to steal the centrepiece) to cover a break-in to the victim's office
- The Witness was the Instigator's accomplice in the break-in
- They found partial records but not everything — the victim had already given the key file to The Anchor
- The Instigator and Second Board Member have incompatible strategies tonight: recovery vs. burial

---

## PHASE 6 — THE MURDER METHOD

**Method:** Contact poison applied to the centrepiece artifact
**Application:** Coating on the artifact surface; victim handled it naturally as the donor/guest of honor
**Onset:** ~1 hour from contact to full effect
**Residue:** Visible under UV light — on artifact surface, victim's fingers, and Thief's gloves (red herring)
**Timeline:** Poison applied pre-ball; victim present and functioning for ~1 hour; then declined and withdrew

**Three UV evidence paths (no fixed scan event):**
1. Investigating The Thief reveals residue on gloves
2. Investigating the centrepiece artifact reveals residue
3. Investigating the storage room reveals poison accessed recently, UV traces

---

## PHASE 7 — THE SIXTEEN CHARACTERS

**Working names and roles:**

| Working Name | Role | Primary Thread |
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

**Optional characters (can be dropped without breaking game):**
- The Anchor — cipher component moves to clue deck
- The Latecomer — time of death anchor moves to clue card near body

**Performers (2 slots for players beyond 16):**
- Designed after solver web is complete
- Hold contextual clues, not load-bearing information
- Each can answer "what do I contribute?" with something specific

---

## PHASE 8 — KEY CHARACTER RELATIONSHIPS

**Real-life couples playing romantically entangled characters:**
- Rose → The Protector / Simone → The Fraudster (dating IRL)
- ⚠️ Talk with Rose privately before game — she killed for her real-life partner's character; Simone discovers this mid-game
- Anton → The Witness / Shivani → The Anchor (dating IRL, lower stakes)

**Key post-casting conversations needed:**
- Rose: private briefing on emotional weight of the arc
- Michael C. (The Claimant): briefing on active investigator role and photograph prop

**Casting (confirmed):**

| Player | Working Name |
|---|---|
| Michael C. | The Claimant |
| Atharva | The Heir |
| Rose | The Protector |
| Simone | The Fraudster |
| Nikoo | The Thief |
| Katrina | The Reporter |
| Anton | The Witness |
| Shivani | The Anchor |
| Richard | The Protégé |
| Michelle | The Steward |
| Ethan | The Latecomer |
| Eddie | The Chemist |
| + 4 TBD | Partner, Researcher, Instigator, Second Board Member |

---

## PHASE 9 — GAME MECHANICS (LOCKED)

### Investigation System
- Action points (finite, spent to investigate locations or characters)
- Role-based access tiers:
  - Staff/researchers: back areas, storage, access logs, staff spaces
  - Board members: financial records, administrative documentation
  - Guests: exhibition floor, east corridor, reception area freely
- Interdependence is structural — no tier can solve the mystery alone

### Clue Deck System
- Each character has a dedicated clue deck ordered surface → deep
- Investigating a character draws the first card not yet publicly revealed or previously drawn by that player
- Multiple players can hold the same card simultaneously
- Cards: publicly revealed (irrefutable, advances deck for all) OR verbally repeated (can be doubted/lied about)
- Investigated character does NOT know what was drawn
- Exhausted deck: player is notified, no action point spent

### Conflict Resolution — Hot Seat
- Any player can call a Hot Seat on any character at any time
- 3 minutes of open questioning from anyone present
- Questioned character options: answer truthfully / invoke a Refusal (2 per player) / offer Voluntary Disclosure
- Declining the Hot Seat entirely costs one Refusal — visible social choice
- Voluntary Disclosure: one labeled card per character packet, real information they can surface at any moment on their own terms

### Information Handling
- Restricted information presented as character psychology, never as rules
- Every restricted piece has: concealment motivation (why stay silent?) + disclosure motivation (what would change that?)
- Player test: if you can explain in character why you're silent, it's working

### Vote Structure
Two simultaneous secret ballots at game end:
1. WHO IS THE MURDERER? → The Protector
2. WHAT WAS THE VICTIM HIDING? → The embezzlement AND the Crestline family origins (both required for full credit)

---

## PHASE 10 — PUZZLE DESIGN PRINCIPLES

**Path redundancy vs. puzzle redundancy:**
- Puzzles have one clean answer
- The higher truth requires three independent paths — the puzzle is one path, not all three

**Domain knowledge as puzzle keys:**
- Each domain expert has a "What you know that others might need" section
- They offer expertise proactively, not just when asked

**Three confirmed puzzle threads:**
1. Researcher's provenance cross-reference → proves family secret documentation discrepancy
2. Chemist's compound identification → confirms previous murder connection to current method
3. Fraudster's authentication examination → confirms centrepiece is a replica

**Production constraints:**
- Primary: paper printer
- Secondary: 3D printing
- Aesthetic: museum-appropriate, aged paper treatment
- Avoid: complex assembly, fragile items

---

## PHASE 11 — THE FIVE LOCATIONS

### Location 1 — The Storage Room
- Visit 1 (~6:30–6:50pm): The Protector accesses chemical storage, removes vial
- Visit 2 (~6:45–7:15pm): The Second Board Member searches filing area independently (didn't know about office break-in)
- Evidence: missing vial, UV trace, anomalous access log, disturbed filing area, possible staff witness

### Location 2 — The Victim's Private Office
- Pre-ball (~5:00–6:30pm): Victim composing correspondence
- Break-in (~6:50–7:15pm): Instigator + Witness; Witness forced the lock
- Evidence: forced lock (scratch marks, bent latch), missing records gap, financial document (clue 1), the letter (clue 2), the Witness's pocketed document, Instigator's access revocation history

**The letter:**
- Major link: Fraudster's situation becoming unstable, decision approaching
- Minor link: Protégé referenced — victim knew they had partial knowledge of Fraudster situation

**The victim's notebook (7 entries):**
1. First embezzlement distribution — figure, business abbreviation, checkmark
2. Researcher's suppression — deliberate, completed
3. Claimant contact — pending, deliberate outreach
4. Fraudster — circle (unresolved)
5. Fraudster — dash (decision made, release pending)
6. Protector — atypical response, resistance elevated, source unclear, monitor, caution
7. Day before ball: "Remaining: F. — release pending. C. — account to be settled. Planned: A. — file transfer, ball. Board — their problem now. Last night."
- Transfer to Anchor absent from completed entries — final action never recorded

### Location 3 — The Exhibition Floor
- Event 1 (~6:30–6:50pm): Protector applies poison to centrepiece
- Event 2 (~6:50–7:05pm): Thief swaps artifact with replica
- Event 3 (~7:00pm): Ball opens
- Event 4 (~7:00–8:00pm): Victim's final hour — three documented conversations
- Event 5 (~8:10–8:20pm): Latecomer follows victim, victim collapses, Latecomer leaves, Researcher finds body

**Three final conversations:**
- ~7:15pm: Victim + Claimant — oblique warning ("people who've looked into this before didn't find it comfortable")
- ~7:30pm: Victim + Protégé — early symptoms noticed, dismissed as tiredness
- ~7:45pm: Victim + Anchor — transfers missing file, explicit instructions to keep hidden, directed request

### Location 4 — The East Corridor
- The founding photograph: Crestline grandfather, secondary uncaptioned figure (Ashford ancestor)
- The small room: victim died here, door left ajar by Latecomer
- Evidence: positioned body (care, no struggle), UV residue on victim's fingers, victim's notebook on person
- Location clue card: character observed moving through corridor in a hurry ~8:10pm

### Location 5 — The Entrance and Reception Area
- Card 1 (any access): Guest register with arrival times
- Card 2 (staff/board): Staff incident log — unfamiliar person near centrepiece pre-opening
- Card 3 (staff/board): Access logs summary
- Card 4 (board/persuasion): Instigator's access revocation record
- GM-held: Reception desk staff observations (Protector/Fraudster arrival, Latecomer's manner, Second Board Member's movement)

---

## PHASE 12 — THE REPORTER / RESEARCHER RELATIONSHIP

**Canonical history (locked):**
The Researcher shared preliminary provenance findings with the Reporter, believing them trustworthy. The Reporter published something before the Researcher was ready — not the full story, but enough to flag the Researcher's involvement. The victim's board allies used the publication to suppress the Researcher's paper. Both blame the other. Both are partially right.

**Each packet describes it from their own vantage:**
- Researcher: "You shared findings with a journalist you trusted. They published before you were ready. The board used it to kill your paper."
- Reporter: "You published carefully based on information a source shared freely. The source blamed you when their institution weaponized it against them."

**The Anchor's choice:**
The Anchor must choose between the Reporter and Researcher as the recipient of the missing file. The choice is exclusive — the one not chosen becomes aware mid-game and may become hostile. Pros/cons of each written into the Anchor's packet. This choice is player agency, not a predetermined path.

---

## PHASE 13 — DECK AUDIT (IN PROGRESS)

**Design principle established:**
Deck cards should be evidential, not psychological. Concrete objects, observable behaviors, verifiable facts, specific things said or done. Not inner monologue, feelings, or vague memories.

**Two card types:**
- Elicited: surfaces through direct conversation and the right questions
- Observable: surfaces through examining the character's person, possessions, or behavior

**Claimant deck (locked, 4 cards):**
1. Family photograph — details, inscription (Observable)
2. Victim's oblique warning — exact phrasing at the ball (Elicited)
3. Original correspondence from the victim — letters received before the ball (Elicited/Observable)
4. Ashford family history fragments — the inherited story (Elicited, deep card)
- Three-clue path for Card 3: Claimant's personal copies / museum administrative copy / victim's notebook Entry 3

**Heir deck (in progress):**
- Card 1: Connection to founding photograph — they were observed spending time at it, troubled by something in it (Observable, surface card)
- Cards 2-4: TBD — must be evidential not psychological

---

## OPEN QUESTIONS REMAINING

- [ ] All character names (victim, 16 solvers, ancestors)
- [ ] Museum and foundation name
- [ ] Physical form of memorial artifact
- [ ] The specific fragment the Heir carries (locked room / name / date — which one?)
- [ ] Deck audit — Cards 2-4 for most characters
- [ ] Cipher design — what it looks like, how it's distributed, what the business name reveals
- [ ] Precise action point counts per player
- [ ] The Witness's placement in the timeline (storage room visit deferred)
- [ ] Performer character designs
- [ ] Safety tool specifics (X-card vs. open door vs. other)
- [ ] Game run sheet / GM guide
- [ ] Individual character packets (the actual writing)
- [ ] Prop list and production plan
- [ ] Invitation and player briefing materials

---

## PHASE 13 — PRODUCTION LAYER

*All design questions resolved. Production artifacts generated, audited, and distributed.*

### Player-facing artifacts produced
- **16 character packets** drafted, polished, and distributed to players. Each ~5–7 pages: bio, costume, Tonight, timeline (where applicable), cards, voluntary disclosure, rules, safety tools.
- **Player intro handout** — rules, two-phase economy, safety tools, vote structure.
- **Master Roleplay Prompts table** — Phase 1 mingling reference, every character + Free Hook in one page.
- **Cast list** — name-only player-to-character mapping.
- **All-cards reference** — every character + location card in one printable, scissor-cuttable document.
- **8 prop documents** — cipher fragments (Beatrice's transaction log, Rachel's whistleblower list, Felix's research paper), Albie's pocketed lineage chart, Edward's half-finished letter to Marcus, Edward's notebook, Aldridge & Co. registration, calendar/correspondence release.

### GM-side production artifacts
- **Pre-game briefing scripts** for the 10 emotionally-loaded roles (Chloe, Michelle, Rose, Simone, Atharva, Michael C., Morgan, Samantha, Sam, Sydney).
- **Timeline cheat-sheet** — chronological one-page reference of all 16 character timelines.
- **GM cue cards** — exact phrasing for every designed beat (T=25 cue, T=30 body discovery, T=50 UV scan, T=75 calendar release, T=105 original artifact, T=130 confrontation pressure, vote, debrief).

### Quality passes done
- **Metainfo leak audit:** 12 fixes across 7 packets (poisoning/embezzlement/family-secret references in framing sections that pre-told card content).
- **Working-title substitution:** all-caps and sentence-case role labels (THE PROTECTOR, the Chemist, etc.) replaced with character names across player-facing docs. Idempotent script at `scripts/substitute_working_titles.py`.
- **Cross-character consistency check:** all 16 timelines audited for overlap conflicts. Clean.
- **Card audit:** every threshold-gated card verified to add substantive new content (not just reactive confirmation). One card reworked: Olivia's Card 3, replaced reactive psychological closure with new content (Edward's last-weeks documentation pattern + observation of Beatrice/board recruitment).
- **Margot's deck restructured** to 4 cards (added a non-UV-gated entry-point Card 1 so investigators get traction on her without needing UV first). Numbering and cross-references corrected throughout.

### Tooling
- `scripts/md_to_pdf.py` — convert all production markdown to styled PDFs via Edge headless. Uses `markdown` library + custom CSS. Output in `docs/production/pdfs/{packets,props,cards,reference,gm}/`.
- `scripts/build_all_cards.py` — extract and reformat character + location cards into the all-cards reference. Handles the `md_in_html` quirks (markdown="1" attribute, blank-line-before-list rules) so bullets render properly inside card frames.
- `scripts/substitute_working_titles.py` — one-shot substitution pass.

### Remaining work
Operational only — printing, prop assembly, pre-game briefings, venue staging. Design layer is sealed.
