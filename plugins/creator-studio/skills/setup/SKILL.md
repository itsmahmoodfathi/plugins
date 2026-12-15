---
name: setup
description: Sets up a creator's studio folder the first time, or checks it later. Interviews the creator in a few short questions, writes AGENTS.md, CLAUDE.md, HANDOFF.md and studio/ (brand kit, voice, content system, taste), checks the tools on this computer and whether a plugin update is out. Use for "set up my studio", "start", "onboard me", "change my brand colours", "is everything installed", or when another skill finds no studio/brand.json.
---

# Set up the studio

Plugin root: `${CLAUDE_PLUGIN_ROOT}` (if that text was not replaced by a path, the root is two folders above this file).
Scripts: `${CLAUDE_PLUGIN_ROOT}/scripts`. Templates: `${CLAUDE_PLUGIN_ROOT}/templates/project`.

The creator's own data (brand, voice, taste, posts) lives in THEIR project folder, never inside the plugin,
so plugin updates never overwrite it.

## 1. Check the computer (silently first)
Run `python3 ${CLAUDE_PLUGIN_ROOT}/scripts/doctor.py --update`.
- All required tools found: say nothing about tools.
- Missing ffmpeg: say in one line what it is for and give the one install command for their system. Ask before installing.
- Update available: offer it in one line, with the command the script printed.
- Optional tools (Whisper, Playwright, Pillow) are offered only when a task needs them.

## 2. Find or create the studio folder
- If the current folder (or a parent) has `studio/brand.json`, this is a check-up: read it, show the current kit in 5 lines and ask what to change.
- Otherwise ask once where the studio should live (default: the current folder) and copy the templates there:
  `cp -n -R ${CLAUDE_PLUGIN_ROOT}/templates/project/. <folder>/` (never overwrite an existing file).

## 3. Interview (one message, numbered, each with a default they can accept)
1. Studio or channel name, and handle.
2. Who it is for, in one line.
3. Language on screen and in speech (and right-to-left or not).
4. Brand colours: background, text, one accent, one highlight (hex, or "pick for me": then propose 2 palettes that pass 4.5:1 contrast with `scripts/contrast.py`).
5. Fonts installed on their computer for headings and body (or keep the system defaults). Only fonts whose licence allows their use.
6. Platforms they post on and their usual posting time and time zone.
7. 3 to 5 content pillars, and one series idea if they have one.
8. Paste 3 lines they wrote or said that sound like them (for studio/voice.md).

Write the answers into studio/brand.json, studio/voice.md, studio/content-system.md and the placeholders in AGENTS.md and HANDOFF.md.
Run `python3 ${CLAUDE_PLUGIN_ROOT}/scripts/contrast.py` from the studio folder and fix any FAIL before finishing.

## 4. Finish
- Show the folder tree and a 5-line summary of their kit.
- Tell them the next step in one line: "Say: plan a post about <topic>."
- Never put the creator's personal details, photos or fonts into the plugin folder or any public place.

## Other assistants (ChatGPT, Codex, Gemini, Cursor)
AGENTS.md is read by most coding assistants. For a chat assistant without files, paste AGENTS.md and studio/*.md into the project instructions or knowledge.
