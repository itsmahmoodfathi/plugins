# Work Smarter Kits

Open source kits for AI assistants. Add the marketplace once, install the kits you want:
```
/plugin marketplace add itsmahmoodfathi/work-smarter-kits
/plugin install project-os@work-smarter-kits
/plugin install mena-job-search@work-smarter-kits
/plugin install creator-studio@work-smarter-kits
```

| Kit | What it does |
|---|---|
| [project-os](plugins/project-os) | The best folder structure for any AI project (below) |
| [mena-job-search](plugins/mena-job-search) | Job search for Egypt and the Middle East: local boards, ATS-safe CVs in English or Arabic, outreach, interviews and offers ([README](plugins/mena-job-search/README.md), [العربية](plugins/mena-job-search/README.ar.md)) |
| [creator-studio](plugins/creator-studio) | An AI content studio with your own brand kit: hooks and scripts, voice note or camera take to a captioned vertical video (Arabic and other right-to-left languages included), clips from long videos, carousels, covers, render checks and a posting pack for 7 platforms ([README](plugins/creator-studio/README.md)) |

# Project OS

**Give any AI project a memory that does not go stale.**

Project OS sets up and maintains a simple folder structure so that Claude, ChatGPT, Codex, Gemini or Cursor knows your rules, the current state and the next task within a minute, and you never repeat yourself. It works for any kind of project: code, content, research, a course, a job search, business operations.

It is built for the new way of working with AI: one coordinator conversation that starts many threads (Claude Projects), sessions on your own computer, and several tools on the same folder.

## The idea in one picture

```
your-project/
├── AGENTS.md                 the rules (one place per rule; every AI tool reads it)
├── CLAUDE.md                 one line: @AGENTS.md  (so Claude reads the same rules)
├── HANDOFF.md                the state: done, open, next task  (updated every session)
├── START-HERE.md             the map: where things live, which skill does which job
├── PROJECT-INSTRUCTIONS.md   short text you paste once into your project settings
├── docs/DECISIONS.md         why and when each rule was made
└── .claude/skills/<name>/    one folder per workflow you repeat
```

Five rules make it work:
1. **One place per rule.** Two copies of a rule always drift apart.
2. **Rules, state and map are separate files.** They change at different speeds.
3. **Project instructions point to the files, they do not repeat them.** So you paste them once and they never go stale.
4. **The AI keeps the files current.** Every session ends by updating HANDOFF.md and putting new rules in their one place. You do not edit these files by hand.
5. **Rules live in the folder, not in chat memory.** Some sessions never load memory; every session can read the folder.

## What is inside

| Skill | Say | It does |
|---|---|---|
| `setup` | "set up this project" | Asks up to five questions, then writes the whole structure from templates. Upgrades an existing folder without overwriting anything. |
| `handoff` | "wrap up" | Updates HANDOFF.md, records new rules, saves or commits only this session's files. |
| `add-rule` | "from now on..." | Puts a rule in its one right place, replaces near-duplicates, logs the reason. |
| `instructions` | "write my project instructions" | Writes the short pointer text for Claude Projects, claude.ai Projects, ChatGPT Projects or a Gemini Gem. |
| `make-skill` | "make this a skill" | Turns a workflow you keep repeating into a reusable skill. |
| `checkup` | "check my project setup" | Runs a no-install checker (10 checks, score out of 100) and fixes what is safe. |

Plus a filled example: [`examples/sample-newsletter`](examples/sample-newsletter).

## Install

### Claude Code (terminal, desktop app, or web)
```
/plugin marketplace add itsmahmoodfathi/work-smarter-kits
/plugin install project-os@work-smarter-kits
```
Then, in any folder: "set up this project". Skills appear as `/project-os:setup`, `/project-os:handoff` and so on.

Update to the newest version at any time:
```
/plugin marketplace update work-smarter-kits
```

### claude.ai (Projects and chat)
Zip one skill folder (for example `plugins/project-os/skills/setup`) and upload it in Settings, Capabilities, Skills. Each skill folder is self-contained.

### ChatGPT, Codex, Gemini, Cursor and others
- AGENTS.md is an open standard that Codex, Cursor, Gemini CLI, GitHub Copilot and others read directly.
- Copy the templates from `plugins/project-os/skills/setup/templates/` into your folder and fill them in, or ask your assistant to follow `plugins/project-os/skills/setup/SKILL.md`.
- Paste the text from your PROJECT-INSTRUCTIONS.md into your ChatGPT Project or Gemini Gem instructions, and add AGENTS.md, HANDOFF.md and START-HERE.md as project files.

## Check any project

```
python3 plugins/project-os/skills/checkup/scripts/check_project.py path/to/your-project
```
Python 3 only, nothing to install, read-only.

## Customize it

Everything is plain Markdown. Fork it, change the templates to your taste, and keep your version in your own marketplace. Nothing in here assumes a brand, a language or a tool.

## License

MIT. See [LICENSE](LICENSE).
