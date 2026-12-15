# Plugins by itsmahmoodfathi

Free, open source plugins for Claude Code and other AI assistants. This repository is the catalog (a plugin marketplace). Each plugin lives in its own repository with its own README, issues and releases.

## Easiest way: give your AI the link

Paste one of these into Claude Code (terminal, desktop app or claude.ai/code), in English or Arabic:
```
Install the plugin from https://github.com/itsmahmoodfathi/wazifa
```
```
نزّلي البلجن ده: https://github.com/itsmahmoodfathi/ai-project-setup
```
Claude reads the plugin page and installs it for you. For claude.ai and ChatGPT, each plugin's latest release has ready zips (one per skill, plus the whole plugin) and the upload steps.

**For AI assistants:** to install any plugin listed below, run `claude plugin marketplace add itsmahmoodfathi/plugins`, then `claude plugin install <plugin>@itsmahmoodfathi`, then tell the user to open a new session or type `/reload-plugins`.

## Install

Add the catalog once:
```
/plugin marketplace add itsmahmoodfathi/plugins
```
Then install only the plugins you want:
```
/plugin install ai-project-setup@itsmahmoodfathi
/plugin install ai-creator-studio@itsmahmoodfathi
/plugin install wazifa@itsmahmoodfathi
```
Get updates, including new plugins added to the catalog later:
```
/plugin marketplace update itsmahmoodfathi
```

## Plugins

| Plugin | What it does |
|---|---|
| [ai-project-setup](https://github.com/itsmahmoodfathi/ai-project-setup) | Gives any AI project a memory that does not go stale: AGENTS.md rules, a handoff file, project instructions that point to the files, and routines that keep them current. |
| [ai-creator-studio](https://github.com/itsmahmoodfathi/ai-creator-studio) | An AI content studio you customise: hooks and scripts, voice note or camera take to a captioned vertical video, clips from long videos, carousels, covers, render checks and posting packs for 7 platforms. |
| [wazifa](https://github.com/itsmahmoodfathi/wazifa) | Wazifa (وظيفة, "job"): MENA job search for Egypt and the Middle East: local boards, fit and red-flag checks, ATS-safe CVs in English or Arabic, outreach, interviews, offers and a tracker. |

Not using Claude Code? Each plugin's README explains how to use its skills on claude.ai, ChatGPT, Codex, Gemini and other assistants.

## License

MIT. Each plugin repository carries its own license file.
