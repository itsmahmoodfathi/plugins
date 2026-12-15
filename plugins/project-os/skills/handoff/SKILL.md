---
name: handoff
description: Ends a work session the Project OS way - updates HANDOFF.md with state, open items and the next task, records any rule change in its one place, and saves or commits only the files this session changed. Use for "wrap up", "end the session", "update the handoff", "save state", or before a long break or a context reset.
---

# Hand off

Goal: the next session, in any tool, can continue from HANDOFF.md alone, without asking the person anything.

## Steps
1. **List what this session changed**: files created or edited, decisions made, things left open. If the folder is a git repository, use `git status` and `git diff --stat`, and count only your own changes, never another session's uncommitted files.
2. **Update HANDOFF.md** (create it from the setup skill's template if missing):
   - Set `Last updated:` to today's date and who you are (tool and session or thread name).
   - Add one entry on top of "State": date, what was done, where the result is (paths or links), what is still open.
   - Rewrite "Next task" so it is one specific task the next session can start without asking. Add the recommended model and effort.
   - Move anything waiting on the person or someone else to "Open", with who and since when.
   - Delete entries that are fully done and that nothing depends on. Git keeps history. Keep the file short enough to read in a minute.
3. **Rules**: if the person made a lasting decision in this session (a preference, a "from now on", an approval rule), put it in its one place in AGENTS.md, change an existing rule rather than adding a near-duplicate, and add the date and reason to docs/DECISIONS.md. Use the `add-rule` skill for this.
4. **Map**: if files moved or a new workflow or skill exists, update START-HERE.md.
5. **Save**:
   - Git: stage with explicit paths only (never `git add .` or `git add -A`), commit with a message that says what changed, push if this project's AGENTS.md says to.
   - If you cannot push or save (no access, read-only copy), write `NOT SAVED: <files and what is in them>` in HANDOFF.md and say so in your last message.
6. **Tell the person** in two or three lines: what is done, what is open for them (as a numbered list of exact steps), and the next task.

## Never
- Never write secrets, passwords, tokens or private personal details into HANDOFF.md.
- Never mark something done that you did not check.
- Never keep a standing rule only in chat memory.
