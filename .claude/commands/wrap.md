---
description: Summarize this session's decisions, update README, commit, and push.
---

Wrap up this work session.

1. **Identify what's worth preserving from this conversation.** Locked decisions, completed deck cards, design principles established, dead ends we deliberately ruled out. Ignore tangents and noise.

2. **Update [README.md](../../README.md):**
   - Move newly-completed items out of *Current Work in Progress* and into a brief *Completed* note where they belong.
   - Strike through or remove resolved items in *What Still Needs to be Designed*.
   - Add new in-progress items if we left something mid-stream, with a short note on where to pick up.
   - Keep the section terse — only what would matter to a future session.

3. **Update other canonical documents if we changed their underlying truth.** If we locked a card for a character, the deck audit notes belong in `working-notes/game_notes.md` or wherever that character's deck lives. If a plot fact shifted, `docs/story_bible.md`. If knowledge flow changed, `docs/information_web.md`.

4. **Commit:**
   - Stage modified files explicitly by name. Do not use `git add -A` or `git add .`.
   - Write a commit message that describes the *decision*, not the edit. Good: "Lock Heir Card 1: founding photograph observation". Bad: "update README".

5. **Push.** If `git remote -v` shows no remote, skip the push and tell me — I'll set one up before next session.

If nothing meaningful was decided this session, say so and skip steps 2–5.
