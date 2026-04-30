# Game Mechanics — Locked

*This document contains the locked game mechanics, design guardrails, and puzzle design principles. Plot and threads live in [`docs/story_bible.md`](../docs/story_bible.md). Per-character data lives in [`docs/characters/`](../docs/characters/). Information architecture and timelines live in [`docs/information_web.md`](../docs/information_web.md). Casting and safety live in [`docs/casting.md`](../docs/casting.md).*

---

## INVESTIGATION SYSTEM

### Two-phase economy

The investigation runs in two phases:

**Phase 1 — Mingling (first 30 minutes).** No action points. Every character has one **Free Hook** entry — a publicly-visible roleplay invitation (a costume detail, posture, observable behavior) printed on a master roleplay-prompt table that all players receive at the start of play. Any player can approach any character and ask about their hook freely. The hook is the conversational entry point; the actual scene that follows is roleplay, not card-draw. Use this phase for introductions, ice-breaking, scanning the room.

**Phase 2 — Investigation (after 30 minutes).** Action points begin. Each player receives **1 AP every 30 minutes**. APs are spent to investigate a character's deck (Cards 1–4) or a location. The Free Hook is not in the deck — it sits outside as a public-knowledge slot.

The phase transition is signalled by a designed beat — typically the announcement of the murder investigation or the UV light scan from `information_web.md` Part Six. The transition is the moment energy shifts from mingling to deduction.

### The Free Hook

Each character's packet contains exactly one Free Hook — a one-line, publicly-observable detail the character is comfortable being seen with. It does NOT count against the deck. It is meant to:

- Be visible to anyone in the room without investigation
- Invite a natural conversational opening (*"What's that you're carrying?"*, *"You've been at that photograph for a while — anything interesting?"*)
- NOT expose the character's agenda or any restricted information

The hook is delivered to all players via a master Roleplay Prompts table at the start of play, listing each character (working name + actual name) alongside their hook. This means players can decide who to approach during Phase 1 based on what catches their eye.

### Action Points (locked)

During Phase 2, each player receives **1 AP every 30 minutes**. Spending a point allows investigation of a character's deck or a location. Spending one AP draws one card.

**Total: 4 APs per player** across the game, distributed at the start of each Phase 2 window:
- T = 30 min (start of Act 2): 1st AP
- T = 60 min: 2nd AP
- T = 90 min (start of Act 3): 3rd AP
- T = 120 min: 4th AP
- T = 150 min: Phase 2 ends; no more APs awarded; Act 4 (testimonies and vote) begins

**Accumulating, not strict cadence.** APs are awarded on schedule, but unspent APs accumulate into later windows — players are not forced to spend each AP within its 30-min window. This gives players flexibility while pacing still encourages timely investigation.

**Total investigation budget across the room:**
- 4 APs × 14 players = 56 investigations
- Distributed across 16 character decks (~50 cards) + 5 location decks (~22 cards) = ~72 total cards available
- Most targets will be investigated 2-3 times across the game; some less popular targets may only see one visit
- Players will draw ~50% of available cards across the room, leaving 50% surfaced through roleplay, Hot Seats, and shared discussion

**Investigators may revisit a target across windows.** Spending an AP on a character whose Card 1 has already been drawn surfaces Card 2 (the next undrawn card). Multiple players can independently draw the same card; cards default to "verbally repeated" (subject to lying or doubt) until publicly revealed.

**GM may award a 5th AP to all players** if pacing runs slow and additional investigation windows are needed before Act 4. Use sparingly — most games should land at 4.

### Role-Based Access

### Role-Based Access
Not all locations are accessible to all characters. Access is determined by character background and role:

- **Museum staff and researchers:** Can access the back corridor, storage room, conservation area, access logs, and staff-only spaces. Cannot access board administrative records without a board member present.
- **Board members:** Can access financial records, administrative documentation, and board meeting minutes. Can access staff areas with plausible justification.
- **Guests and outside characters:** Can access the exhibition floor, east corridor, and reception area freely. Cannot access staff or administrative areas without negotiating access through a character who has clearance.
- **Cross-access:** Some characters have hybrid access through specific relationships — e.g., the Protector's connection to the Fraudster grants unusual access; the Researcher's institutional role gives partial staff access.

This creates natural interdependence. Staff can reach evidence guests can't. Guests have social access staff members lack. Board members hold administrative information nobody else can reach.

### Asymmetric Access Design
Each access tier has clues the other tiers cannot reach directly. The full picture requires cross-tier collaboration. A guest who wants access log information must work with a staff character. A staff member who needs financial records must work with a board character. This is built into the clue distribution, not announced as a rule.

---

## CLUE DECK SYSTEM

Each character has a dedicated clue deck, ordered surface → deep. (See per-character files in [`docs/characters/`](../docs/characters/) for individual decks.) Each of the five game locations also has its own deck — see [`docs/locations.md`](../docs/locations.md). Locations are entirely Observable; characters mix Observable and Elicited cards.

**Card custody:**
- **Character decks are held by the players themselves** (in their packets). When another player spends an AP to investigate them, the holder draws and surfaces the next undrawn card to that investigator. Each investigator independently progresses through the holder's deck (Card 1 first; subsequent investigations by the same investigator surface Card 2, then Card 3, etc.). Multiple investigators can independently hold the same card from the same character.
- **Location decks are GM-controlled.** Investigators come to the GM to spend APs on a location. The GM tracks which cards have surfaced to which investigators.

**Two investigation surfaces:**
- **Character decks** carry personal accounts, memories, expertise, body-language observations, confessions. Mix of Observable (external observation, distributed witness accounts) and Elicited (memories, confessions, the character's voice).
- **Location decks** carry physical evidence, paper trails, environmental observations. All Observable. Some location cards have access tier requirements (any / staff / board / persuasion).

When designing a card, ask: is this content *about who the character is* (character deck) or *about what is in the world* (location deck)? Paper trails specifically about a character (their access history, their grants) belong at locations; the character's *response to* or *behavior around* that paper trail belongs in the character's deck. Cross-pointers between character decks and location cards are documented in each character file.

**Drawing rules:**
- Investigating a character draws the first card not yet publicly revealed or previously drawn by that player
- Multiple players can hold the same card simultaneously
- Cards are either **publicly revealed** (irrefutable, advances the deck for all players) OR **verbally repeated** (subject to lying or doubt)
- For Observable cards, the investigated character may not know what was drawn. For Elicited cards, both sides know an elicited exchange is in progress (see card types below).
- If the deck is exhausted, the investigating player is notified and no action point is spent

### Card types — locked

- **Observable** — surfaces immediately upon investigation. The GM hands the investigator a card describing what they observe (object, behavior, document, environment detail). The investigated player may not be informed.

- **Elicited** — surfaces through structured conversation. Both sides receive prompts:
  - **Investigator** receives a prompt card naming the topic and confirming the investigatee must answer truthfully — e.g., *"Ask the Heir about their grandmother. They must answer truthfully and surface specific information."* The bullet content is *not* included on the investigator's prompt; the substance comes through actually having the conversation.
  - **Investigatee** holds a parallel reveal-on-trigger entry in their packet listing the specific bullets they must surface when the topic comes up, with explicit framing latitude — e.g., *"If asked about your grandmother, you must reveal: [bullets]. Frame however you like — reluctant admission, emotional moment, sideways reference — but the information comes out."*

  Both players know an elicited beat is firing. The investigatee chooses *how*, never *whether*. Investigators never spend an AP and learn nothing.

### Threshold-gated cards

Deep cards may be gated by a character's threshold (the trigger condition under which their concealment-vs-disclosure calculation flips). When such a card is drawn pre-threshold:

- The investigator's AP is still spent
- The investigatee gives a pre-threshold deflection that signals a gate exists — e.g., *"I'm not ready to share this,"* *"I won't burn what I have without verification,"* or a character-appropriate denial. Pre-threshold deflection content is itself written into the packet alongside the post-threshold reveal
- The card content is held; the GM tracks that this card is "ready to fire" once the threshold trigger occurs
- When the threshold trigger occurs (typically a discoverable event in play — another character's reveal, a piece of physical evidence surfacing, an assembled circumstantial case — not a wall-clock timer), the held content surfaces. Either back to the investigator who originally hit the gate, or as a public release moment, depending on framing

This preserves character psychology (the investigatee behaves consistently with their threshold) while preventing the investigator's AP spend from being wasted. The pre-threshold deflection is itself information — investigators learn that a gate exists and what triggers it.

### Card design rules

(See [`.claude/skills/clue-card-design/SKILL.md`](../.claude/skills/clue-card-design/SKILL.md) for full guidance.)

- Cards must be evidential (concrete observable things), not psychological (feelings, vague memories)
- Each character has a Free Hook (publicly-known roleplay invitation, see *Two-phase economy* above) PLUS up to 4 deck cards. The Free Hook is not Card 1 — Card 1 is the first AP-investigated card and may carry real information.
- Deep cards are gated by the character's threshold
- Performer-leaning characters (fragment-keepers like the Heir) should mix self-centered fragments with at least one card that moves another character's story forward
- **GM-doc vs physical card:** the per-character files in `docs/characters/` are GM-side and may include context the investigator wouldn't have (thread names, threshold trigger conditions, design rationale). The actual physical card given to the investigator must use only language the investigator could plausibly know to use. When designing each card, mark the investigator-prompt portion as "physical card text" so production can pull it cleanly.
- **Threshold parity rule:** a card's threshold must not create a *mutual dependency* with another character's card at the same or greater depth. The intent is to prevent threshold deadlock — two cards each waiting on the other to fire. Same-depth dependencies are acceptable when the dependency runs one direction only and the other card is reachable through paths independent of this card. When a same-depth dependency exists, document it explicitly with a "Threshold parity check" note explaining why it's not a deadlock. Card 4 thresholds should still strongly prefer Card 3 or shallower triggers from others; deeper-than-self dependencies (Card 3 depending on Card 4 from another character) remain disallowed because they cannot be reached without the deeper card already firing.
- **New-information rule:** every card must reveal information to the investigator that they could not have known from prior cards already in play. A card whose content is purely a confirmation of something the investigator already knows fails this rule and should be redesigned.
- **No-assumed-knowledge rule:** the physical-card investigator prompt must use only language the investigator can plausibly produce given the cards they've already drawn (theirs and others' that have been publicly revealed). Because investigators draw cards in order (1 → 2 → 3 → 4), each card's prompt may build on its own preceding cards and any publicly-revealed information from other characters — but must not assume specific knowledge from cards the investigator hasn't seen. Generic topical questions ("about her work, her sources") are always safe; specific named entities ("the whistleblower she knew") are only safe if those entities have been surfaced previously.

---

## CONFLICT RESOLUTION — HOT SEAT

The Hot Seat is the **public-pressure** counterpart to private deck investigation. Where deck investigation is one-on-one, sequential, AP-mediated, and surfaces one card at a time, the Hot Seat is room-wide, simultaneous, and produces public irrefutable testimony. The two mechanics complement each other; neither replaces the other.

### Structure
A player calls a Hot Seat by directing it at any other character. The targeted character is placed in the center of the room for **three minutes** of open questioning from anyone present.

### Caps (locked)
- **1 call per player.** Each player may call exactly one Hot Seat over the course of the game. This makes the call a deliberate strategic choice — players save it for the target where coalition pressure will produce the most.
- **2 calls received per character.** Each character may be the target of at most two Hot Seats across the game. Once a character has been Hot-Seated twice, no further Hot Seats may be called against them.

### Compelled disclosure
The targeted character must answer questions truthfully. **There are no Refusals** — the elicited-card mechanic already gives characters framing latitude (you choose *how* you answer, not *whether*), and the threshold-gating mechanic already controls when deep content surfaces. Adding a Refusal layer on top would duplicate signaling and offer ways out that contradict the deck system.

The character may still:
- **Invoke their Voluntary Disclosure** (see below) to redirect the room's attention
- **Frame their answer with as much latitude as the elicited mechanic permits** — reluctant admission, sideways reference, emotional moment, etc. — but the substantive content must come out

### How the Hot Seat interacts with the deck

A Hot Seat can extract elicited card content **without an AP cost**. If a question's answer is in the targeted character's deck, the answer surfaces. This is one of the Hot Seat's structural powers: it short-circuits the per-card AP investigation when the room is willing to spend its limited calls.

Hot Seat content surfaces **publicly** by default — no "verbally repeated, subject to lying or doubt" ambiguity. What comes out in the Hot Seat is in front of the room.

### Hot Seat and threshold-gated cards

A Hot Seat **can fire** a threshold-gated card when the card's documented triggers include **social-pressure-style conditions** — phrases like "Hot Seat pressure," "explicit framing pressure," "direct accusation," "confronted with assembled evidence," or "the cost of silence has begun to exceed the cost of disclosure." For these cards, the Hot Seat itself is one valid trigger.

A Hot Seat **cannot fire** a threshold-gated card whose triggers are **exclusively hard-evidence-based** — physical evidence (UV residue, paper trail, examined object) or knowledge-gates (the character must have *learned* something specific). Examples that cannot be forced by Hot Seat alone:
- THE PROTECTOR's UV-residue card (Card 3) — requires actual UV examination of her person
- THE RESEARCHER's compromised-funding card (Card 3) — requires the Researcher to have learned the funding was compromised
- THE PROTÉGÉ's SBM-realization card (Card 3) — requires the Protégé to have learned the SBM relationship was financial
- THE ANCHOR's choice card (Card 3) — requires the Anchor to understand what the cipher fragment means

For these cards, a Hot Seat may extract pre-threshold deflection content (which is itself information — the room learns the gate exists), but the deep content stays held until the documented hard-evidence or knowledge condition fires through the appropriate channel.

### Calling cost
Calling a Hot Seat costs the player one of their single Hot Seat calls (see caps above). Beyond that, it costs nothing — there is no Refusal economy or reputation cost for calling.

### Why caps matter

With 14-16 players and a 1-per-player call cap, the room produces at most ~14-16 Hot Seats across the game. The 2-per-character receiving cap means popular suspects (THE PROTECTOR, THE INSTIGATOR) hit their cap quickly and gain protection from further Hot Seat dogpiling. Lower-suspicion characters may never be Hot-Seated. This forces players to spend their call on the highest-leverage target — the character whose deck content or threshold-firing they most want to surface publicly.

---

## VOLUNTARY DISCLOSURE

Each character's packet contains one clearly labeled **Voluntary Disclosure** — a specific piece of real information, written out in plain language, that the player can surface at any moment of their choosing.

### When to use it
- To redirect attention away from a more dangerous question
- To control the narrative by revealing something on your own terms before someone else surfaces it
- To buy credibility by appearing cooperative
- To create a dramatic moment at a time of your choosing

### Design rules for voluntary disclosures
- Must be genuinely useful to the investigation — not a decoy
- Must be something the character would plausibly choose to reveal at a moment of their choosing
- Must redirect attention toward another character or thread, not simply away from the disclosing character
- Is written in plain language in the packet — the player can read it aloud or paraphrase

The voluntary disclosure is spent once used. After disclosure, the information is public.

---

## RESTRICTED INFORMATION AND THRESHOLDS

### The principle
Some information in a character's packet cannot be shared until specific conditions are met. **These conditions are never presented as rules. They are presented as character psychology** — the internal reasoning that makes a character choose not to share something, and what would have to change for that reasoning to shift.

### How it appears in packets
Every restricted piece of information has two components written in human terms:

*Concealment motivation:* What does this character believe about why staying silent is the right choice right now? Written in first-person voice, grounded in specific fear, loyalty, or calculation.

*Disclosure motivation:* What would have to change — emotionally, situationally, evidentially — for that belief to shift? Written as a specific situational/emotional trigger, not a game condition.

### Wrong vs. right framing

**Wrong (rule-shaped):** "You cannot reveal your involvement in the previous murder until another player presents physical evidence of the poison method."

**Right (psychology-shaped):** "You have kept this buried for years because you believed it would never surface. If physical evidence of the method appears — the kind that could be traced — staying silent stops protecting you and starts endangering you. At that point, controlling the narrative is more valuable than maintaining the silence. You would need to get ahead of it."

### The player test
If a player can explain in character why they're not sharing something, the restriction is working correctly. If they have to say "my character can't tell you that yet," the packet has been written as a rule rather than a psychology — rewrite.

---

## REPUTATION TOKENS — RETIRED

The Reputation Tokens mechanic has been retired. Originally designed as a lightweight social-standing resource (gaining via voluntary disclosure / credible testimony; spending via Refusals or declining Hot Seats), it became redundant once Refusals were removed from the Hot Seat. With no compelling spend or gain mechanics, no end-of-game payoff, and no integration with the deck or Hot Seat systems, retaining it would bloat the rules without adding play value.

The functions Reputation Tokens were meant to serve are now distributed across other mechanics:
- **Visible social standing** is produced by publicly revealed cards (deck system) and Hot Seat outcomes (compelled public testimony)
- **Cost of declining engagement** is produced by Hot Seat caps (1 call per player; 2 received per character)
- **Reward for cooperation** is produced by Voluntary Disclosure as a narrative-control move

---

## VOTE STRUCTURE

Two simultaneous anonymous ballots at the end of the game.

**Question 1: WHO IS THE MURDERER?**
The answer is: The Protector.

**Question 2: WHAT WAS THE VICTIM HIDING?**
Full credit requires both answers: the embezzlement AND the Crestline family origins.
Partial credit for one.

**Reveal sequence:** Both ballots are revealed simultaneously. The GM then walks through the full solution, surfacing information that didn't surface during play. The debrief reveals how the two secrets intersected in the victim's operation and why he chose to bank both rather than use either.

---

## DESIGN GUARDRAILS

These principles came out of prior game experience and are non-negotiable for this design:

- **No literal disguises** or "secretly a different character" mechanics — caused confusion in the previous game with a group who know each other in real life
- **No combat** or conflict mechanics that devolve into 1v1 mechanical battles — replaced by the Hot Seat and Reputation Tokens
- **Every character must feel genuinely relevant** to the main mystery — no one is a tourist
- **Design goals that structurally require information sharing** rather than instructing players to share — Nordic LARP philosophy, secrets are fuel to be burned

---

## PUZZLE DESIGN PRINCIPLES

### Path redundancy vs. puzzle redundancy
Puzzles do not need three internal solutions. Each puzzle has one clean answer. What requires three independent paths is the *higher truth* the puzzle contributes to — the puzzle is one of those paths, not all three.

Every puzzle must answer two questions before it is designed:
1. What truth does solving this unlock?
2. What are the other two paths to that same truth?

Players who solve the puzzle get there efficiently and with intellectual satisfaction. Players who never find the puzzle reach the same truth through social investigation or other clues. Neither group is blocked.

### Domain knowledge as puzzle keys
Characters with specialist knowledge have a **"What you know that others might need"** section in their packet — plain language description of their expertise with permission to offer it proactively during play. Not waiting to be asked — actively flagging their area as a resource.

### Current domain knowledge holders
- **The Researcher** — artifact provenance history; cross-referencing dates and documentation
- **The Chemist** — forensic chemistry; compound identification from UV evidence
- **The Fraudster** — authentication expertise; replica vs. original identification
- **The Reporter** — investigative pattern recognition; contextualizing suppression evidence
- **The Anchor** — holds the missing file; cipher component

### Domain-knowledge moments (not paper-and-pencil puzzles)

The following are reframings of what an earlier draft labeled as "puzzles." On reflection these are domain-knowledge moments — they require character expertise to surface, not paper-and-pencil puzzle-solving by the player. They're proactive offers during play, not gated reveals that require deciphering.

1. **Researcher's provenance cross-reference** (Researcher Card 2) → proves family secret documentation discrepancy
2. **Chemist's compound identification** (Chemist Card 2) → confirms poison method matches previous murder
3. **Fraudster's authentication examination** (Fraudster Card 1) → confirms centrepiece is a replica

Each is one of three paths to its higher truth. None block progress if unsolved.

### The cipher — the one true puzzle

The cipher is the only paper-and-pencil-style puzzle in the design. See [`docs/information_web.md`](../docs/information_web.md) Part Six for the full design.

**Mechanic:** cross-reference puzzle. Players combine documents and the answer emerges through pattern-matching, not decoding.

**Fragments:** distributed across THE ANCHOR (Card 1, transaction log), THE REPORTER (Card 2, whistleblower's names-of-interest list), THE RESEARCHER (Card 2, provenance paper footnote). Two fragments suffice to surface the answer; three confirm.

**Independent corroboration:** [`docs/locations.md`](../docs/locations.md) Location 5 Card 7 (vendor registration records) provides the same reveal directly through Reception records investigation.

**Resolution:** Aldridge & Co. (placeholder name) is the embezzlement laundering conduit. THE STEWARD is the registered owner. The four unwitting recipients (Anchor, Thief, Claimant, Researcher) all received funds *through* Aldridge.

---

## PRODUCTION CONSTRAINTS

- **Primary fabrication:** paper printer — documents, records, correspondence, annotations, clue cards
- **Secondary fabrication:** 3D printing for physical props where needed
- **Aesthetic:** thematic, museum-appropriate — aged paper treatment, formal typefaces, period-consistent design
- **Avoid:** complex assembly, fragile items, anything non-replaceable if damaged
- **UV light:** primary physical evidence mechanic for poison residue (key prop — must be acquired)
