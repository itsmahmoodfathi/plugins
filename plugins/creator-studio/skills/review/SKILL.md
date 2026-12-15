---
name: review
description: Checks a finished render before the creator sees it - extracts and looks at real frames, measures loudness and true peak, runs the final-file check (black frames, freezes, silences, size, codec), contrast and safe zones, and writes a short report with what passed, what was fixed and what still needs the creator's eyes and ears. Use after every render, or for "check the video", "QA this", "is it ready".
---

# Review a render

Scripts: `${CLAUDE_PLUGIN_ROOT}/scripts` (S). Checklist: `${CLAUDE_PLUGIN_ROOT}/references/review-checklist.md`.
This is self-review: useful, never a replacement for the creator's own watch and listen.

## Steps
1. `python3 S/final_check.py out/vNNN/final.mp4 --expect 1080x1920` (add `--lufs -14` for generated audio). Any FAIL stops delivery.
2. `python3 S/frames.py out/vNNN/final.mp4 out/vNNN/frames --count 12`, plus `--at` for frame 0, every scene change and the last second. LOOK at each frame: text whole and readable, no word cut or overlapping, faces not covered, brand colours right, nothing important in the safe zones.
3. `python3 S/safezone.py out/vNNN/thumbnail-frame0.png out/vNNN/frames/safezone.png` and look at it.
4. `python3 S/contrast.py` for the brand pairs used.
5. Audio: `python3 S/measure_audio.py out/vNNN/final.mp4`. Voice clear, no clipping (true peak at or under -1 dBTP), sound effects audible but under the voice.
6. Two critique passes on the real frames, as a skeptical editor: (a) does the first second stop the scroll, (b) does something meaningful change every 1 to 3 s, (c) is there one clear idea and one CTA. Fix what you can (at most two repair rounds), then stop.
7. Write out/vNNN/report.md: what was checked, the numbers, what was fixed, known limits, and exactly what the creator should watch for (with timestamps).
8. After the creator approves a change, add the general lesson to studio/taste.md.
