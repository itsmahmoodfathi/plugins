# Start here

The map of this folder. Pointers only: rules are in AGENTS.md, state is in HANDOFF.md.

## Start prompt
Paste this to start any new session in any tool:
```
Start. Read AGENTS.md, START-HERE.md and HANDOFF.md in this folder, then do the Next task. Stop only for decisions and approvals that are mine.
```

## Where things live (one source each)
| What | File or folder |
|---|---|
| Rules | AGENTS.md |
| State and next task | HANDOFF.md |
| Decisions and their reasons | `docs/DECISIONS.md` |
| Text for the chat product's project settings | PROJECT-INSTRUCTIONS.md |
| Drafts and their source notes | `drafts/` |

## Routing: I want to...
| I want to | Use | Notes |
|---|---|---|
| Write a new issue | `.claude/skills/write-issue/SKILL.md` | One issue per session |
| Change a rule | AGENTS.md, then docs/DECISIONS.md | One place per rule |

## Who does what
| Who | Does | Never does |
|---|---|---|
| Owner | Picks topics, approves and schedules each issue | |
| AI sessions | Research, drafts, source checks, keeping these files current | Sending or scheduling an issue |

## Model and effort
| Work | Suggested |
|---|---|
| Quick questions, small edits | Fast model or low effort |
| Drafting an issue | Strong model, medium effort |
| Rethinking the format | Strong model, high effort |
