# Player Packet Template

*Schema for generating a player-facing character packet. Each of the 16 packets follows this template, populated from the GM-side character files in `docs/characters/`.*

*The packets use character names throughout (no `THE PROTECTOR` working titles in player-facing text). The GM-side files retain the working titles for design clarity.*

---

## STANDARD PACKET STRUCTURE

```
# [CHARACTER NAME]
*[One-line tagline drawn from the character file's tagline]*

## Welcome to The Unveiling
[Brief frame: two-phase economy, AP allocation. ~3 sentences.]

## Costume inspiration (optional)
[2-3 sentences. The character's general look at a black-tie ball.
Specific to the role and any prop they wear (locket, brooch, etc.).
Marked as optional — the player can adapt freely.]

## Who you are
[Long, immersive bio in second-person present-tense narrative voice.
Includes:]
- Their family / professional background
- Names of key relationships woven in (NOT a separate section)
- The character's life-experience context for the things they know
- The card content woven into the bio narratively (so they enter the
  game knowing themselves fully, not learning about themselves from
  cards)
- Their intent for the evening — why they came, what they're hoping for
- Pre-murder events EXPERIENCED can be referenced briefly in the bio,
  but the chronological record goes in the Tonight / timeline section

[Optional sub-section: "What you don't know (metagame priming — not
your character's knowledge)". Used for characters whose packets need
to surface what *other people* may discover about them tonight, so the
player can play the character authentically as not knowing those
things. The convention is established in the player intro handout
(`player_intro.md`). Only include for characters where the metagame
gap is meaningful — typically the killer (Diana), characters with
hidden history, characters with physical evidence on their person they
don't know about.]

## Tonight
[Shared narrative section, with per-character closing note. Sets the
stage for the evening: the anniversary ball, the texture of the first
hour, the body discovery as an upcoming event, the phase transition.
~3 paragraphs of shared content, then a closing personal note.]

**Tense convention:** the present (the ball in progress, Edward
circulating) is in present tense. The body discovery — which the player
knows is coming, even if the character does not yet — is in future tense
("at approximately 8:20pm, Felix Bramwell will return to the main
floor visibly shaken"). It's fine for players to know what's coming;
Phase 1's mingling is performed from the in-character "before
discovery" perspective.

The shared content covers:
- The event: fifth anniversary ball at The Crestline Museum, organized
  by The Crestline Foundation, celebrating Edward Whitfield's donation
- The texture of the first hour (present tense): champagne, canapés,
  performed warmth, Edward circulating
- The body discovery (future tense): at approximately 8:20pm, Felix
  Bramwell will return from the east corridor having found the body.
  He will raise the alarm. From that moment, the room will become an
  investigation.

The per-character closing note adds 1-3 sentences specific to the
character's experience of Phase 1 (what they have been doing during
the ball before the body's discovery).

## Your timeline (if applicable)
[For characters who participated in or witnessed pre-murder events,
a bulleted personal timeline. Cross-checked against info_web.md PART
SEVEN. Format:
- ~6:25pm — Arrived...
- ~6:30pm — ...
This is the chronological record of what they did and what they
remember. Distinct from the Tonight narrative section — that one is
about framing; this one is about specifics.]

## What you're hiding
[Brief: the psychological frame. What you protect, why you protect it,
what kinds of questions make you tighten. NOT the specific bullets —
those are in the cards section.]

## What might change tonight
[Vague about specifics. Doesn't telegraph what other characters will
bring. Frame as character psychology:]

"There may be a moment tonight when [generic description of trigger
condition without naming who or how]. When that arrives, [internal
shift]. The choice that follows is yours."

[NO mention of specific other characters by name unless the character
already knows them.]

## Behavioral orientation
[One paragraph. Pulled from the character file.]

## Domain knowledge (if applicable)
[For characters with proactive expertise — Researcher, Chemist,
Fraudster, Reporter, Anchor. What you can offer the room if a topic
comes up; no AP required to volunteer.]

## Your cards (player-held)
[Mechanical, clear. Format:]

You hold the cards listed below. When another player spends an AP to
investigate you, you surface the next undrawn card to them. Each
investigator independently starts at Card 1.

### Card 1 — [Title]
**Type:** Observable / Elicited
[For Observable: just describe what they observe.]
[For Elicited:]
**Trigger topic:** [if asked about X / if approached on Y]
**You must reveal:**
- [bullet]
- [bullet]
**Framing:** [reluctant / emotional / sideways / professional analysis /
etc.]

### Card 2 — [Title]
[Same format]

### Card 3 — [Title; threshold-gated if applicable]
**Threshold:** [vague-about-other-characters trigger description]

**Pre-threshold:** if drawn before trigger fires, deflect. Suggested
deflection: *"[example phrase]."* The AP is spent; the content is
held until the trigger fires (then surfaces, often publicly).

**Post-threshold reveal — Trigger topic:** [if asked about X]
**You must reveal:**
- [bullets]
**Framing:** [how to deliver]

### Card 4 — [Title — if applicable]
[Same structure]

## Your Voluntary Disclosure
*One-time use; you choose when. Once disclosed, the content is public.*

> **[Disclosure title]**
>
> *"[Disclosure content as the character would deliver it.]"*

[Brief note on what this contributes / why it matters / when it's
useful.]

## Game rules — quick reference
[Standard inclusion: AP, Hot Seat (1 call/player, 2 received/character,
no Refusals), elicited mechanic, threshold-gated cards, Voluntary
Disclosure, vote.]

## Safety tools
- X-card, open door, content warnings.

## At the end of the evening
[Redacted to avoid spoiling answers:]

You'll vote on two questions:
1. Who is the murderer?
2. What was the victim hiding?

Question 2 may have multiple correct answers; full credit requires
identifying everything substantive the room uncovered. Partial credit
for partial answers. A structured debrief follows, out of character.
```

## NOTES FOR THE PACKET-GENERATION PROCESS

When generating each character's packet from their GM file:

1. **Substitute names throughout.** Replace `THE PROTECTOR` → "Diana Marlowe", etc. Same for all 16 character names + the victim (Edward Whitfield) + historical names (Augustus Crestline, Edmund Crestline, William Ashford, Reginald Crestline, James Pendle). The character names are listed in `docs/story_bible.md` CHARACTER NAMES section.

2. **Reframe to second-person present-tense.** GM files describe the character in third person; packets address the player as the character.

3. **Bio includes card content.** The player should enter the game knowing their character fully — including the things they would naturally know about themselves. The bio weaves in the content of the cards narratively, so the cards section is purely about *when and how to surface* that content during play.

4. **Bio includes named relationships.** Don't have a separate "Key relationships" section. Weave names of relevant other characters into the bio narratively — but only those the character would already know going into the evening.

5. **Bio includes the character's pre-murder timeline** if they participated in or witnessed pre-murder events. List their movements/observations as a "Your timeline" section after the bio. Cross-check against `docs/information_web.md` PART SEVEN (Location-by-Location) to ensure consistency.

6. **Threshold section is vague about other characters.** Do NOT name specific other characters in the threshold trigger conditions — that telegraphs the design. Use phrases like "when something arrives — a piece of evidence, a name spoken in the right context, a recognition you can finally place — that gives you what you've been missing." Players should make discoveries organically, not look for the listed trigger conditions.

7. **Cards section is purely mechanical.** Trigger topic, bullets to reveal, framing latitude. No narrative; the narrative is in the bio. Cards section answers: *what do I do when investigated?*

8. **Strip GM-only metadata.** Do not include:
   - "Three-clue positioning" notes
   - "Threshold parity check" notes
   - Specific card numbers for other characters' decks (e.g., "Reporter Card 3" is GM language; player packets refer to events by content)
   - Design rationale
   - References to other docs
   - Cast pairing notes / IRL pairing references
   - Casting and player-name references

9. **Length target:** each packet ~4-7 pages when printed. Bio + timeline expand the packet versus the original draft. Characters without pre-murder events (Heir, Partner, Reporter, etc.) will be shorter; characters with rich pre-murder action (Protector, Thief, Witness, Latecomer) will be longer.

## CHARACTERS WITH PRE-MURDER TIMELINES

These characters need a "Your timeline" section in their packet:

- **Diana Marlowe (Protector):** poison application 6:30-6:50pm; partner-side activities
- **Margot Ridley (Thief):** centrepiece swap 6:50-7:05pm
- **Cordelia Vance (Instigator):** office break-in 6:50-7:15pm
- **Albie Finch (Witness):** office break-in accomplice (memory gap covers most; the timeline notes what they CAN remember and where the gap sits)
- **Jonathan Holst (SBM):** storage room visit 6:45-7:15pm (separate filing search)
- **Helen Ashby (Steward):** pre-event setup eyewitness observation
- **Owen Hargrove (Latecomer):** arrived early; passed through corridor; found victim dying ~8:00-8:10pm; left without raising alarm
- **Felix Bramwell (Researcher):** found body at ~8:20pm; raised alarm publicly
- **Olivia Tremaine (Protégé):** last conversation with victim ~7:30pm
- **Daniel Ashford (Claimant):** victim's warning conversation ~7:15pm
- **Beatrice Ellis (Anchor):** file transfer at 7:45pm
- **Marcus Calder (Fraudster):** present at setup with Diana; saw her brief separation; had a conversation with the victim; observed victim with Olivia

These characters do NOT need a timeline section (their pre-murder activity is non-distinctive):

- **Theodore Crestline (Heir)** — arrived as a guest; mingled
- **Margaret Holroyd (Partner)** — arrived as part of the family contingent; observed the Heir
- **Rachel Donovan (Reporter)** — arrived as a guest with a notebook; mingled and observed
