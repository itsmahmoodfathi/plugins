---
name: checkup
description: Audits a project folder's AI setup and fixes what is safe to fix - missing core files, CLAUDE.md not importing AGENTS.md, a stale HANDOFF.md, placeholders left in, broken file pointers, rules copied in two places, files grown too long, project instructions over the limit. Use for "check my project setup", "audit the structure", "why does Claude keep forgetting", or once a month.
---

# Project checkup

## Steps
1. **Run the checker** from the project root (Python 3, no installs needed):
   ```bash
   python3 "${CLAUDE_PLUGIN_ROOT}/skills/checkup/scripts/check_project.py" .
   ```
   If that path does not resolve (outside Claude Code, or the skill was uploaded on its own), run `scripts/check_project.py` from the folder next to this SKILL.md. If you cannot run Python, do the same checks by reading the files: the list is in the script's header.
2. **Read the report.** Each line is PASS, WARN or FAIL with the file and the reason.
3. **Then judge what a script cannot**, by reading AGENTS.md, START-HERE.md and HANDOFF.md:
   - Rules that contradict each other, or say the same thing in different words.
   - Rules that are really state ("this week we...") and belong in HANDOFF.md.
   - Steps of one workflow written into AGENTS.md that should be a skill.
   - A "Next task" in HANDOFF.md that a new session could not start without asking.
   - A missing "Needs my yes first" item for anything that publishes, sends, spends or deletes.
4. **Fix** what is safe and reversible (placeholders with known answers, the CLAUDE.md import, broken pointers, moving history to docs/DECISIONS.md, a clearer Next task). Ask before deleting or rewriting any rule.
5. **Report** in a few lines: what you fixed, what needs the person's decision (with your recommendation), and the score from the checker before and after.
