# Contributing

1. Keep kits generic: no personal names, handles, brand colours, fonts, photos or media. Examples use neutral sample values.
2. Skills: one folder per skill with a `SKILL.md` (name and a description that says when to use it). Keep it short and point to `references/` for depth.
3. Scripts: Python standard library plus ffmpeg. Optional extras must degrade gracefully with a one-line install hint.
4. Add or update a smoke test in `plugins/<kit>/tests/run_tests.sh` using synthetic media only.
5. Run before every pull request:
   ```bash
   python3 tools/privacy_check.py
   claude plugin validate . && claude plugin validate plugins/creator-studio
   bash plugins/creator-studio/tests/run_tests.sh
   ```
6. Releases: `python3 tools/release.py <kit> patch|minor|major "what changed"`, then tag and push. Users receive an update only when the version changes.
