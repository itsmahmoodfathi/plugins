---
name: make-skill
description: Turns a workflow that keeps repeating in a project into a project skill (.claude/skills/<name>/SKILL.md) that any session can follow, and adds it to the START-HERE.md routing table. Use for "make this a skill", "save this workflow", "we do this every week", or when the same multi-step task has been done three times.
---

# Make a project skill

Goal: a repeated workflow becomes a short, reliable recipe, so every session does it the same good way and nobody explains it again.

## Steps
1. **Find the real workflow.** Read how it was done last time (chat, HANDOFF.md, the files it produced). Write down the inputs, the steps, the checks and the output.
2. **Name it** in kebab-case for the result it delivers: `weekly-report`, `release`, `apply-to-job`. Do not start the name with `claude` or `anthropic`.
3. **Write `.claude/skills/<name>/SKILL.md`** from the setup skill's `templates/skill-example/SKILL.md`:
   - `description`: what it produces and the phrases that should trigger it. This line decides when the skill is used, so make it specific. Say when not to use it.
   - Steps that a new session can follow without asking. Put commands in code blocks.
   - "Done means": the concrete checks, ideally checks on the real output.
   - "Never": the mistakes that already happened once.
   - Keep it under about 300 lines. Long reference material goes in files next to SKILL.md that the steps point to.
4. **Remove duplicates**: if AGENTS.md or START-HERE.md held the detailed steps, replace them with a pointer to the skill.
5. **Add a row** to the START-HERE.md routing table: "I want to ..." then the skill name.
6. **Try it** on the next real case and fix what was unclear. Record the date in docs/DECISIONS.md.

## Portable
A SKILL.md folder is an open format. The same folder works in Claude Code (`.claude/skills/`), as an uploaded skill on claude.ai (zip the folder), and in other agents that read SKILL.md files.
