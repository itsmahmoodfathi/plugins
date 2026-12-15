---
name: long-video
description: Turns a long 16:9 talking video (8 to 15 minutes, camera or screen) into a YouTube-ready video with captions, chapters and description, plus 2 vertical clips with their own hooks for shorts and reels. Use for "long video", "YouTube video", "make clips from my video", "chapters", "podcast to shorts", or a landscape recording.
---

# Long video and clips

Scripts: `${CLAUDE_PLUGIN_ROOT}/scripts` (S). Read AGENTS.md and studio/taste.md first.

## Long video
1. Inspect and look at frames (`S/frames.py media/long.mp4 out/look --every 60`). Measure audio.
2. Transcript: `python3 S/transcribe.py media/long.mp4 words.json` (faster-whisper strongly recommended for long files).
3. Chapters: 4 to 8, at real topic changes, first one at 0:00, titles of 2 to 5 words. Write YouTube chapters (`0:00 Title` lines) into copy.json.
4. Captions: `python3 S/captions.py words.json out/ --size 1920x1080` (upload the srt; burn in only if the creator wants).
5. Render (when graphics or captions are burned in): `python3 S/render_reel.py --video media/long.mp4 --long --ass out/captions.ass --out out/`. A long render is slow: offer a low-resolution check first.
6. Thumbnail: the creator's face plus 2 to 4 words (covers skill).

## Clips (2 by default, more only when a moment has its own hook)
1. Find moments that stand alone: a claim plus its proof, a story with a turn, a strong opinion. 30 to 60 s each. List start, end, the hook line and why it works; the creator picks.
2. Cut: `python3 S/cut_clip.py media/long.mp4 12:05 12:52 media/clip1.mp4 --mode crop --x 0.5` (crop around one person) or `--mode blur` (screens, two people).
3. Re-time captions for the clip (transcribe the clip), add a 6-word cover hook and a final line pointing to the full video, render with `render_reel.py --video`.
4. Check every clip with the review skill.
