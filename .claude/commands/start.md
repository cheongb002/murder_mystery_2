---
description: Pull latest, skim project state, and brief me on where we left off.
---

Start of work session. Get oriented and brief me concisely.

1. **Pull latest from remote** if one is configured. If `git remote -v` is empty, skip silently.

2. **Skim recent state:**
   - `git log --oneline -10` — last ten commits, to see what was decided recently
   - `git status` — flag any uncommitted local changes left over from a prior session
   - Read [README.md](../../README.md) in full — especially *Current Work in Progress* and *What Still Needs to be Designed*

3. **Do not pre-load the canonical docs** (`docs/story_bible.md`, `docs/information_web.md`, `working-notes/game_notes.md`, `working-notes/conversation_history.md`). Read them on demand when the task at hand requires it. The README is the orientation surface.

4. **Brief me — under ~120 words total:**
   - One short paragraph: where we left off, drawn from README's *Current Work in Progress* and recent commits
   - One line if relevant: uncommitted work or unpushed commits worth flagging
   - One question: what should we work on this session?

The point is to land in context fast, not deliver a status report.
