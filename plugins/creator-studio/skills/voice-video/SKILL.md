---
name: voice-video
description: Turns a recorded voice note or a generated (AI) voice into a finished vertical video with the creator's brand - word-timed captions, a designed cover on frame 0, the handle, and optional background image or footage - rendered with ffmpeg, then checked. Use for "voice to video", "make a reel from my recording", "I recorded the voice", "turn this audio into a short", or a voice file plus a script in a post folder.
---

# Voice to video

Scripts: `${CLAUDE_PLUGIN_ROOT}/scripts` (S below). Read the creator's AGENTS.md and studio/taste.md first.
Needs an approved script.txt (plan skill) and the voice file in posts/NNN-slug/media/.

## Steps
1. **Measure the voice**: `python3 S/measure_audio.py media/voice.*`. Report loudness and true peak in one line.
   - A recorded human voice stays as recorded by default (no levelling, EQ or noise removal) unless the creator asks; it is their sound.
   - A generated voice is levelled: `python3 S/level_audio.py media/voice.wav media/voice-14.wav --lufs -14 --tp -1`.
2. **Pauses**: report only (`python3 S/trim_silence.py media/voice.wav`). Shorten pauses only if the creator asks; list them first.
3. **Timing**: `python3 S/transcribe.py media/voice.wav words.json --script script.txt`
   - With faster-whisper or openai-whisper installed it uses real word timing and keeps the words from the script (dialect and technical terms are never rewritten).
   - Without them it spreads the script over the detected speech (good for line captions). Offer to install faster-whisper (free, MIT) when word timing matters.
   - Compare what was said with the script; captions follow what was actually said.
4. **Captions**: `python3 S/captions.py words.json out/` (srt for platforms, ass to burn in). Mode: `highlight` (spoken word coloured, left-to-right languages), `card` (default for Arabic and other right-to-left text), `word` (one big word at a time).
5. **Cover and render**: write the frame-0 screen hook (6 words or fewer) and render:
   `python3 S/render_reel.py --audio media/voice-14.wav --ass out/captions.ass --cover "<screen hook>" --handle --out out/`
   Optional `--background media/bg.jpg` or a looping clip. Each run makes out/vNNN/ with final.mp4 and thumbnail-frame0.png.
6. **Richer motion (optional)**: for animated scenes, charts and kinetic text, build a Remotion composition (if the Remotion skills are installed) using the same brand.json values, then mux the voice. Keep one visual style from start to end; every movement must reveal, mark a change, focus attention or connect beats.
7. **Check**: run the review skill (frames, audio, final check, safe zones). Fix at most two rounds, then show the creator.
8. **Stop** for the creator's full watch and listen. The posting skill comes after their yes.
