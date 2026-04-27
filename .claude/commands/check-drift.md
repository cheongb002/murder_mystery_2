---
description: Audit canonical documents for inconsistencies and story drift across threads, characters, and mechanics.
---

Audit the canonical documents for story drift — contradictions, unintended divergences, and three-clue rule violations between storylines, character entries, and locked mechanics.

This benefits from broad scanning across multiple files at once. Spawn an Explore agent (very thorough) with the instructions below, then summarize the findings for me.

---

**Read in this order:**
1. `docs/story_bible.md` — canonical world, plot, all 16 character entries
2. `docs/information_web.md` — knowledge matrix, revelation paths, three-clue redundancy, timeline locations
3. `working-notes/game_notes.md` — locked mechanics, casting, puzzle principles
4. `working-notes/conversation_history.md` — decision log

**Look for:**

- **Plot contradictions** — a fact stated one way in the bible and differently in the information web (who knows what, when something happened, who was where)
- **Character drift** — a character's described behavior, threshold, or knowledge in their entry conflicting with how they appear in interaction pairs, clue paths, or timeline events
- **Thread inconsistency** — the four plot threads each have load-bearing events; flag when one thread's logic implies something that contradicts another
- **Mechanics drift** — a rule stated one way in `game_notes.md` and applied differently in story bible / information web
- **Stale references** — placeholders that newer decisions have already overwritten (e.g. Edmund/William surnames, working titles vs. final names, retired mechanics)
- **Three-clue rule violations** — conclusions where fewer than three independent paths actually exist, despite redundancy claims
- **Timeline conflicts** — events whose stated times overlap impossibly or contradict the locked five-location timeline
- **Threshold incoherence** — a character's threshold condition that can't actually be triggered by the information available in other characters' decks/knowledge

**For each issue, report:**
- The two (or more) places that disagree, with `file:line` references
- A one-line description of the contradiction
- Severity: **blocker** (mystery breaks), **important** (player confusion likely), or **minor** (cleanup)

**Do not auto-fix.** Report findings, then wait for direction on what to resolve.

If nothing meaningful is found, say so concisely — don't pad.
