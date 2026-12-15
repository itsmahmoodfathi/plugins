---
name: camera-video
description: Edits one vertical camera take of the creator (phone or camera) into a finished short - keeps the take whole or shortens pauses on request, adds a cold open, captions, the frame-0 cover, b-roll or screen-recording inserts with their sources, and checks it. Use for "I recorded a take", "edit my video", "remove the pauses", "add captions to this clip", "put b-roll over this", or a vertical .mov or .mp4 of someone talking.
---

# Camera take to short

Scripts: `${CLAUDE_PLUGIN_ROOT}/scripts` (S). Read AGENTS.md and studio/taste.md first. Copy the take into posts/NNN-slug/media/ (originals are never changed).

## Steps
1. **Inspect**: `ffprobe` the file (size, fps, rotation, HDR). Phone HDR (HLG) clips: convert to SDR before joining several clips, or colours go flat.
2. **Frames**: `python3 S/frames.py media/take.mov out/look --count 8` and LOOK at them: framing, light, skin tone. Never darken the creator's face; if you grade, compare face patches before and after.
3. **Audio**: `python3 S/measure_audio.py media/take.mov`. Keep the voice as recorded unless the creator asks.
4. **Cuts**: the default keeps the take whole. Report pauses and repeated lines (`python3 S/trim_silence.py media/take.mov`); apply only what the creator approves (`--apply`). Start the video 2 frames before the first spoken word.
5. **Cold open** (optional, recommended when a later line is stronger than the first): copy the strongest 2 to 4 seconds to the front, then play the take from its start. It is a copy, never a cut. Offer 2 candidates.
6. **Timing and captions**: `python3 S/transcribe.py media/take.mov words.json --script script.txt`, then `python3 S/captions.py words.json out/`.
7. **B-roll and screen inserts**: stock first (sites whose licence allows commercial use without attribution: read the licence page on first use), the company's own official clip for a product demo, your own screen recording for a tool demo. Record every clip's URL, licence and date in posts/NNN-slug/broll-sources.md. Keep the creator's voice under every insert.
8. **Render**: `python3 S/render_reel.py --video media/take-edit.mov --ass out/captions.ass --cover "<screen hook>" --out out/` (centre-cropped to 9:16).
9. **Check** with the review skill, then stop for the creator's watch.
