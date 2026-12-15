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
| Decisions and their reasons | docs/DECISIONS.md |
| Text for the chat product's project settings | PROJECT-INSTRUCTIONS.md |
| {{THING}} | {{PATH}} |

## Routing: I want to...
| I want to | Use | Notes |
|---|---|---|
| {{JOB}} | {{SKILL OR FILE}} | {{NOTE}} |
| Change a rule | AGENTS.md, then docs/DECISIONS.md | One place per rule |

## Who does what
| Who | Does | Never does |
|---|---|---|
| {{PERSON}} | Decisions, approvals, final checks | |
| AI sessions | Planning, drafting, building, checking, keeping these files current | Anything in AGENTS.md "Needs my yes first" without that yes |

## Model and effort
| Work | Suggested |
|---|---|
| Routing, quick questions, small edits | Fast model or low effort |
| Normal work | Strong model, medium effort |
| Design, hard planning, debugging, hard judgement | Strong model, high effort (uses limits faster) |

## Commands
<!-- Code projects: build, test, lint, run. Other projects: delete this section. -->
- {{COMMAND}}: {{what it does}}
