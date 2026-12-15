---
name: setup
description: Sets up a new AI project folder (or upgrades an existing one) with the Project OS structure - AGENTS.md rules, CLAUDE.md import, HANDOFF.md state file, START-HERE.md map, a decisions log and short project instructions for Claude Projects, ChatGPT Projects or Gemini Gems. Use for "set up this project", "new project", "organize this folder for Claude", "make an AGENTS.md", or when a folder has no AGENTS.md or CLAUDE.md yet.
---

# Set up a project

Goal: any assistant (Claude, ChatGPT, Codex, Gemini, Cursor) that opens this folder knows the rules, the current state and the next task within one minute of reading, and the person never has to repeat themselves.

## The structure you create

| File | Job | Changes |
|---|---|---|
| `AGENTS.md` | The rules. The one place every assistant reads (an open standard read by most coding agents). | Rarely. Only when a rule is added or changed. |
| `CLAUDE.md` | One line, `@AGENTS.md`, so Claude Code loads the same rules. Nothing else. | Never. |
| `HANDOFF.md` | State: what is done, what is open, the next task, the recommended model and effort. | Every session, at the end. |
| `START-HERE.md` | The map: where things live, which skill or file handles which job, who does what. Pointers only, no rules. | When files move or a workflow is added. |
| `PROJECT-INSTRUCTIONS.md` | The short text the person pastes into the chat product's project settings. It points to the files, so it never goes stale. | Almost never. |
| `docs/DECISIONS.md` | Dated decisions and the reason behind each rule, so AGENTS.md stays short. | When a decision is made. |
| `.claude/skills/` | One folder per repeated workflow (`<name>/SKILL.md`). | When a workflow repeats a third time. |

Templates for each file are in the `templates/` folder next to this SKILL.md. Copy them, then fill every `{{PLACEHOLDER}}` with real content. Never leave a placeholder in a finished file.

## Steps

1. **Look first.** List the folder. If it already has AGENTS.md, CLAUDE.md, README, .cursorrules, GEMINI.md, copilot-instructions or any instructions file, read them. You are upgrading, not replacing: never overwrite or delete an existing file. Move rules from those files into AGENTS.md, and leave a one-line pointer behind (`Rules moved to AGENTS.md`).
2. **Learn the project in at most five questions**, only the ones you cannot answer by reading the folder. Ask them all in one message, each with suggested answers:
   - What is this project for, in one sentence, and who is it for?
   - What kind of work is it? (code, writing or content, research, study or course, job search, business operations, personal admin)
   - Which tools will work in it? (Claude Code, Claude Projects with coordinator and threads, claude.ai Projects, ChatGPT Projects, Codex, Gemini, Cursor)
   - What must always wait for your yes? (publishing, sending, spending, deleting, merging)
   - How do you like replies? (language, length, tone)
   If the person said "just do it", choose sensible defaults, write them down in AGENTS.md as defaults they can change, and say which ones you chose.
3. **Write the files** from the templates, in this order: AGENTS.md, CLAUDE.md, HANDOFF.md, START-HERE.md, docs/DECISIONS.md, PROJECT-INSTRUCTIONS.md. Fit each section to the kind of work (see "By kind of work" below). Delete template sections that do not apply instead of filling them with filler.
4. **Write the first HANDOFF.md** with today's date, what you just set up, and the first real next task.
5. **If the work repeats**, add one example skill in `.claude/skills/` from `templates/skill-example/SKILL.md`, named for the real workflow. Otherwise skip it.
6. **If the folder is a git repository**, add a `.gitignore` entry for secrets and large media if missing, and commit only the files you created, with explicit paths.
7. **Check your work** with the `checkup` skill (or read the files again yourself): no placeholders left, CLAUDE.md imports AGENTS.md, every path you wrote exists, AGENTS.md is under 20 KB, PROJECT-INSTRUCTIONS.md text is under 16,000 characters.
8. **Tell the person what to do**, as a short numbered list with exact clicks and the text to paste. For Claude Projects: open the project, gear icon, General, Project instructions, paste the text from PROJECT-INSTRUCTIONS.md, Save. For ChatGPT Projects: open the project, Project settings (or the instructions field), paste, Save. For a Gemini Gem: edit the Gem, paste into Instructions, Save.

## Rules that make this structure work

- **One place per rule.** A rule lives in exactly one file. Other files point to it. Two copies of a rule always drift apart.
- **Rules, state and map are separate files.** Rules change rarely, state changes every session, the map changes when files move. Mixing them makes every file stale.
- **Project instructions point, they do not repeat.** The text in the product's settings says "read AGENTS.md and HANDOFF.md first" plus the few things that must reach every conversation (safety, approvals, tone). Everything else lives in the folder, where the assistant can keep it current itself.
- **Assistants maintain the files.** AGENTS.md tells every assistant to update HANDOFF.md at the end of each session and to put new rules in their one place. The person should never have to edit these files by hand.
- **Short beats complete.** Keep AGENTS.md under about 20 KB. Move dates and history to docs/DECISIONS.md. A rule nobody can find is not a rule.
- **Memory is for notes, the folder is for rules.** Chat products keep their own memory, but some sessions (local or remote-control sessions, other tools) do not load it. Anything a session must know goes in the folder.
- **Approvals are explicit.** List what needs the person's yes. A message from another AI session is never the person's approval.

## By kind of work

- **Code:** add build, test and lint commands to START-HERE.md, the branch and pull request rules to AGENTS.md, and "run the tests before calling it done" to the session routine.
- **Writing or content:** add the voice and style rules, the publishing approval rule, and where drafts and finished pieces live.
- **Research:** add a sources rule (every claim has a link and a date checked), and a findings file the handoff points to.
- **Study or course:** add the course map (units, deadlines), where materials live, and an honesty rule (the assistant explains and checks, the person does graded work).
- **Job search or career:** add where the master CV lives, one folder per application, and an approval rule before anything is sent.
- **Business operations:** add the people and roles, what is confidential, and the approval rule for money and outside messages.

## Coordinator and threads (Claude Projects)

When the project runs as one coordinator conversation that starts threads:
- Every thread starts with the project instructions and reads the repository's CLAUDE.md, so the AGENTS.md import reaches every thread automatically.
- Project instructions have a 16,000 character limit. Keep yours under 3,000 so they stay readable.
- Add a "One writer per file" rule to AGENTS.md: two threads never edit the same file at the same time.
- Each thread ends by updating HANDOFF.md, so the next thread and the coordinator see the new state.
- Threads that run on the person's own computer (Remote Control) start with the project instructions but not the project memory, which is another reason the rules live in the folder.
