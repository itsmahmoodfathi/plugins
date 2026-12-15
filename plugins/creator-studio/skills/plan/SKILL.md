---
name: plan
description: Plans a post before anything is recorded or rendered - topic check, packaging (titles and thumbnail first), hook, script in the creator's voice, beat-by-beat scene plan, facts with sources and one call to action. Also runs a batch day (several scripts and one recording brief) and finds timely ideas. Use for "plan a post", "write a script", "give me hooks", "ideas for this week", "batch day", "which format fits this".
---

# Plan a post

Scripts: `${CLAUDE_PLUGIN_ROOT}/scripts`. Craft notes: `${CLAUDE_PLUGIN_ROOT}/references/` (hooks.md, script-craft.md, visual-pacing.md).
Read the creator's AGENTS.md, studio/voice.md, studio/content-system.md and studio/taste.md first. If there is no studio/brand.json, run the setup skill.

Planning only: nothing is recorded, generated or rendered before the creator approves the plan.

## Steps
1. **Folder**: `python3 ${CLAUDE_PLUGIN_ROOT}/scripts/new_post.py "<working title>"` creates posts/NNN-slug/.
2. **Why now**: name the live subject and a dated source (launch, news, trend, season), or mark it evergreen and name the platform it targets. For news, search the web for the latest facts first.
3. **Lane**: voice-video, camera-video, long-video or carousel, with one line of why. Name the creator's effort (minutes of recording, screen recording, extra shooting) because their time is the real limit.
4. **Packaging first**: 10 title candidates, keep the best 3; 2 cover or thumbnail concepts; a screen hook of 6 words or fewer for frame 0.
5. **Hook**: read references/hooks.md. Write 3 spoken first lines of different types, each checked against its failure note. Recommend one.
6. **Script** (script.txt): read references/script-craft.md. One sentence per line, an empty line between sentences, in the creator's voice (studio/voice.md). Story over list: one tension, one turn, one payoff. Estimate length: words divided by speaking pace (default 2.5 words per second; use the creator's measured pace once known). Shorts 20 to 60 s; one-take shorts 60 to 90 s; long videos 8 to 15 min.
7. **Beats** (plan.md table): per beat, what is said, what changes on screen and why it moves. Something meaningful changes every 1 to 3 seconds; a planned pause is fine. Read references/visual-pacing.md and propose at least one visual beyond text and charts.
8. **Facts** (facts.md): every number, name and date with its source. Unsourced claims are cut or said as an example.
9. **One CTA**: follow, comment, save or send. Only promise what exists.
10. Deliver: 2 or 3 angles, 3 endings and the recommended version, ready to paste. Ask once: "Approve the script, hook and plan?"

## Batch day (on request)
1. Research 8 to 12 ideas with dated sources and windows (time-sensitive first).
2. Shortlist by demand and by the creator's minutes.
3. For each kept idea: packaging, scripts (steps 4 to 9).
4. One recording brief (RECORDING-BRIEF.md): outfit fit for the season, light, framing, mic check, take order; and TELEPROMPTER.md, one block per take, one sentence per line.
5. SCHEDULE.md: post, date, time, lane. Nothing is scheduled on any platform from here.
