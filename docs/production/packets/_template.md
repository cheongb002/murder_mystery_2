# Player Packet Template

*Schema for generating a player-facing character packet. Each of the 16 packets follows this template, populated from the GM-side character files in `docs/characters/`.*

*The packets use character names throughout (no `THE PROTECTOR` working titles in player-facing text). The GM-side files retain the working titles for design clarity.*

---

## STANDARD PACKET STRUCTURE

```
# [CHARACTER NAME]
*[One-line tagline drawn from the character file's tagline]*

## Welcome to The Unveiling

You are [Character Name]. This packet contains everything you need to play
your character tonight. Read it before the game; refer to it during play.

The game has two phases:
- **Phase 1 (first 30 min):** mingling. No action points yet. You'll have the
  Master Roleplay Prompts table to help you decide who to approach.
- **Phase 2 (after 30 min):** investigation phase. You receive 1 action
  point every 30 min, up to 4 total. Spend points to investigate locations
  or other characters' decks.

Safety tools, rules summary, and the ballot system are at the end of this
packet.

## Who you are

[Two-paragraph character bio. Pulled from the character file's "tagline"
+ "What they know" + "Behavioral orientation," reframed in second-person
present-tense for the player.]

## What you know coming into the evening

[Bulleted list of the character's starting knowledge. Pulled from the
character file's "What they know" section, with character names substituted
for working titles.]

## What you're hiding

[Pulled from the character file's "What they're hiding" section. Stated as
character psychology — concealment motivation written in character voice.]

## What might change tonight

[Pulled from the character file's "Threshold" section. Each threshold-gated
disclosure includes:]

- **What might shift:** [the threshold trigger condition, in narrative form]
- **What you must surface if pressed:** [the bullets from the elicited card,
  if applicable; or the disclosure content for threshold-gated cards]
- **How to surface it:** [framing latitude — reluctant admission, emotional
  moment, etc.]

## Your behavioral orientation

[Pulled from the character file's "Behavioral orientation" section. One
paragraph framed for the player.]

## Key relationships

[Pulled from the character file's "Key relationships" section, with
character names substituted.]

## What you can offer the room (if applicable)

[Domain knowledge section, if the character has one. Pulled from "Domain
knowledge — What you know that others might need" in the character file.]

## Your Voluntary Disclosure card

[The character's Voluntary Disclosure content, in plain language.
Spendable once, at any time, on the player's own initiative.]

## Cards you hold (when investigated)

[For each card in the character's deck, summarize:]

### Card 1 — [Title]
**If asked about [topic]:** you must reveal:
- [bullets from the card's "must reveal" content]

[Frame as: how to deliver the content. Reluctant, emotional, sideways, etc.]

### Card 2 — [Title]
[Same structure]

### Card 3 — [Title — if threshold-gated, note pre-threshold behavior]
**Pre-threshold (no trigger fired):** deflect. *"[example deflection
phrase]."* The investigator's AP is spent; this content is held until the
trigger fires.

**Once the trigger fires** ([narrative description of the trigger]):
**If asked about [topic]:** you must reveal:
- [bullets]

[Frame as: how to deliver.]

### Card 4 — [Title — if applicable]
[Same structure]

## Game rules — quick reference

[Standard inclusion: AP economy, Hot Seat (1 call per player, 2 received
per character, no Refusals), elicited card mechanic, Voluntary Disclosure,
threshold-gated cards, vote.]

## Safety tools

- **X-card:** if any moment is too much, signal X-card to pause the scene.
- **Open door:** step out anytime without explanation.
- **Content warnings:** manipulation, coercion, death, family trauma,
  poisoning. The game does not include sexual content.

## At the end of the evening

- **Vote** on two questions: WHO IS THE MURDERER? and WHAT WAS THE VICTIM
  HIDING? Full credit on the second requires both: the embezzlement AND
  the Crestline family origins.
- **Debrief:** out-of-character conversation about what you understood vs.
  what you learned at the reveal. Stay or go as feels right.

---
```

## NOTES FOR THE PACKET-GENERATION PROCESS

When generating each character's packet from their GM file:

1. **Substitute names throughout.** Replace `THE PROTECTOR` → "Diana Marlowe", `THE FRAUDSTER` → "Marcus Calder", etc. Same for all 16 character names + the victim (Edward Whitfield) + historical names (Augustus Crestline, Edmund Crestline, William Ashford, Reginald Crestline, James Pendle).

2. **Reframe to second-person present-tense.** GM files describe the character in third person; packets address the player as the character ("you have been carrying this fragment for years," not "they have been carrying this fragment").

3. **Strip GM-only metadata.** Do not include in player packets:
   - "Three-clue positioning" notes
   - "Threshold parity check" notes
   - Cross-pointers to other characters' card numbers
   - Design rationale (e.g., "Card 1 must not expose the agenda")
   - References to other docs (info_web.md, locations.md, etc.)
   - Cast pairing notes
   - Casting and player-name references

4. **Keep the elicited-card content explicit.** Players need to know:
   - What topic triggers the elicited reveal
   - What bullets they must surface
   - The framing latitude they have

5. **Keep threshold-gated cards explicit.** Players need to know:
   - The pre-threshold deflection (what to say if the AP is spent before trigger fires)
   - The trigger condition (in narrative terms)
   - What surfaces post-threshold

6. **Remove production decisions and TBD-flags** that are GM-internal.

7. **Length target:** each packet ~3-6 pages when printed. Some characters (e.g., Anchor, Latecomer) may be shorter; the Protector packet is the longest.
