#!/usr/bin/env python3
"""Project OS checkup: audits a project folder's AI setup. Read-only.

Usage: python3 check_project.py [PROJECT_DIR] [--json] [--stale-days N]

Checks (each PASS, WARN or FAIL):
  1. Core files exist: AGENTS.md, CLAUDE.md, HANDOFF.md, START-HERE.md.
  2. CLAUDE.md imports AGENTS.md (a line "@AGENTS.md") and holds no rules of its own.
  3. AGENTS.md size (WARN over 20 KB, FAIL over 40 KB).
  4. HANDOFF.md has "Last updated: YYYY-MM-DD" and it is recent (default 14 days).
  5. HANDOFF.md has a "Next task" section that is not empty.
  6. No {{PLACEHOLDER}} left in the core files or PROJECT-INSTRUCTIONS.md.
  7. File paths written in backticks in AGENTS.md and START-HERE.md exist.
  8. The same rule line does not appear in two core files.
  9. PROJECT-INSTRUCTIONS.md (text below the first '---' line) is under 16,000
     characters (WARN over 3,000).
 10. Each skill in .claude/skills/*/SKILL.md has a name and a description.
Exit code: 1 if any FAIL, else 0. Standard library only.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import sys
from pathlib import Path

CORE = ["AGENTS.md", "CLAUDE.md", "HANDOFF.md", "START-HERE.md"]
PLACEHOLDER = re.compile(r"\{\{[^}]+\}\}")
BACKTICK = re.compile(r"`([^`\s]+)`")
PATHLIKE = re.compile(r"^[\w.\-]+(/[\w.\-<>*]+)*/?$")


def read(p: Path) -> str | None:
    try:
        return p.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError):
        return None


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("root", nargs="?", default=".")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--stale-days", type=int, default=14)
    a = ap.parse_args()
    root = Path(a.root).resolve()
    results: list[dict] = []

    def add(level: str, check: str, msg: str) -> None:
        results.append({"level": level, "check": check, "message": msg})

    # Accept common variants, e.g. HANDOFF-CURRENT.md or TEAM-START-HERE.md.
    aliases = {
        "HANDOFF.md": ["HANDOFF.md", "HANDOFF-*.md", "*HANDOFF*.md"],
        "START-HERE.md": ["START-HERE.md", "*START-HERE*.md"],
    }
    texts = {}
    for name in CORE:
        path = root / name
        for pat in aliases.get(name, [name]):
            hits = sorted(root.glob(pat))
            if hits:
                path = hits[0]
                break
        texts[name] = read(path)
        if path.name != name and texts[name] is not None:
            add("PASS", "core-files", f"{name} found as {path.name}")

    # 1 core files
    for name in CORE:
        if any(r["message"].startswith(name + " found as") for r in results):
            continue
        if texts[name] is None:
            add("FAIL", "core-files", f"{name} is missing (use the setup skill)")
        else:
            add("PASS", "core-files", f"{name} present")

    # 2 CLAUDE.md import
    c = texts["CLAUDE.md"]
    if c is not None:
        if not re.search(r"^@AGENTS\.md\s*$", c, re.M):
            add("FAIL", "claude-import", "CLAUDE.md does not import AGENTS.md (add a line: @AGENTS.md)")
        else:
            rules = [l for l in c.splitlines() if l.strip().startswith(("-", "*")) and "AGENTS.md" not in l]
            if len(rules) > 3:
                add("WARN", "claude-import", f"CLAUDE.md has {len(rules)} rule lines of its own; move them to AGENTS.md")
            else:
                add("PASS", "claude-import", "CLAUDE.md imports AGENTS.md")

    # 3 AGENTS.md size
    ag = texts["AGENTS.md"]
    if ag is not None:
        kb = len(ag.encode("utf-8")) / 1024
        lvl = "FAIL" if kb > 40 else "WARN" if kb > 20 else "PASS"
        add(lvl, "agents-size", f"AGENTS.md is {kb:.1f} KB (aim under 20 KB; move history to docs/DECISIONS.md)")

    # 4, 5 handoff
    h = texts["HANDOFF.md"]
    if h is not None:
        m = re.search(r"Last updated:\s*(\d{4}-\d{2}-\d{2})", h)
        if not m:
            add("WARN", "handoff-date", "HANDOFF.md has no 'Last updated: YYYY-MM-DD' line")
        else:
            try:
                age = (dt.date.today() - dt.date.fromisoformat(m.group(1))).days
                lvl = "WARN" if age > a.stale_days else "PASS"
                add(lvl, "handoff-date", f"HANDOFF.md last updated {m.group(1)} ({age} days ago)")
            except ValueError:
                add("WARN", "handoff-date", f"HANDOFF.md date {m.group(1)} is not a valid date")
        nt = re.search(r"^#+\s*Next task\s*$(.*?)(?=^#+\s|\Z)", h, re.M | re.S | re.I)
        body = re.sub(r"<!--.*?-->", "", nt.group(1), flags=re.S).strip() if nt else ""
        if not nt:
            add("FAIL", "handoff-next", "HANDOFF.md has no 'Next task' section")
        elif not body:
            add("FAIL", "handoff-next", "HANDOFF.md 'Next task' is empty")
        else:
            add("PASS", "handoff-next", "HANDOFF.md names a next task")

    # 6 placeholders
    files6 = CORE + ["PROJECT-INSTRUCTIONS.md", "docs/DECISIONS.md"]
    for name in files6:
        t = texts.get(name) if name in texts else read(root / name)
        if t is None:
            continue
        found = sorted(set(PLACEHOLDER.findall(t)))
        if found:
            add("FAIL", "placeholders", f"{name} still has {len(found)} placeholder(s): {', '.join(found[:4])}")
    if not any(r["check"] == "placeholders" for r in results):
        add("PASS", "placeholders", "no {{placeholders}} left")

    # 7 backtick paths
    broken = []
    for name in ("AGENTS.md", "START-HERE.md"):
        t = texts.get(name)
        if not t:
            continue
        t = re.sub(r"```.*?```", "", t, flags=re.S)
        for ref in BACKTICK.findall(t):
            if not PATHLIKE.match(ref) or "/" not in ref:
                continue
            if any(ch in ref for ch in "<>*") or ref.startswith(("http", "-", "@")):
                continue
            if not (root / ref).exists():
                broken.append(f"{name}: {ref}")
    if broken:
        add("WARN", "pointers", f"{len(broken)} path(s) not found (fine if git-ignored or local-only): " + "; ".join(broken[:6]))
    else:
        add("PASS", "pointers", "every backtick path in AGENTS.md and START-HERE.md exists")

    # 8 duplicated rule lines
    seen: dict[str, str] = {}
    dups = []
    for name in ("AGENTS.md", "START-HERE.md", "CLAUDE.md"):
        t = texts.get(name) or ""
        for line in t.splitlines():
            s = line.strip()
            if not s.startswith(("-", "*")) or len(s) < 40:
                continue
            key = re.sub(r"\W+", " ", s.lower()).strip()
            if key in seen and seen[key] != name:
                dups.append(f"'{s[:60]}' in {seen[key]} and {name}")
            seen.setdefault(key, name)
    if dups:
        add("WARN", "one-place", f"{len(dups)} rule(s) written in two files: " + "; ".join(dups[:3]))
    else:
        add("PASS", "one-place", "no rule line repeated across core files")

    # 9 project instructions length
    pi = None
    for pat in ("PROJECT-INSTRUCTIONS.md", "*PROJECT-INSTRUCTIONS*.md", "*/*PROJECT-INSTRUCTIONS*.md"):
        hits = sorted(root.glob(pat))
        if hits:
            pi = read(hits[0])
            break
    if pi is None:
        add("WARN", "instructions", "PROJECT-INSTRUCTIONS.md missing (use the instructions skill)")
    else:
        parts = re.split(r"^---\s*$", pi, maxsplit=1, flags=re.M)
        body = parts[1] if len(parts) > 1 else pi
        n = len(body.strip())
        lvl = "FAIL" if n > 16000 else "WARN" if n > 3000 else "PASS"
        add(lvl, "instructions", f"project instructions text is {n} characters (limit 16,000, aim under 3,000)")

    # 10 skills
    skills = sorted((root / ".claude" / "skills").glob("*/SKILL.md"))
    bad = []
    for sk in skills:
        t = read(sk) or ""
        fm = re.match(r"^---\s*\n(.*?)\n---", t, re.S)
        ok = fm and re.search(r"^name:\s*\S", fm.group(1), re.M) and re.search(r"^description:\s*\S", fm.group(1), re.M)
        if not ok:
            bad.append(str(sk.relative_to(root)))
    for b in bad:
        add("FAIL", "skills", f"{b} needs front matter with name and description")
    if skills and not bad:
        add("PASS", "skills", f"{len(skills)} skill(s) in .claude/skills, all with name and description")

    fails = sum(r["level"] == "FAIL" for r in results)
    warns = sum(r["level"] == "WARN" for r in results)
    passes = sum(r["level"] == "PASS" for r in results)
    score = round(100 * passes / max(1, len(results)))
    if a.json:
        print(json.dumps({"root": str(root), "score": score, "results": results}, indent=2))
    else:
        print(f"Project OS checkup: {root}")
        for r in results:
            print(f"  {r['level']:<4}  {r['check']:<13} {r['message']}")
        print(f"Score {score}/100  ({passes} pass, {warns} warn, {fails} fail)")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
