# Creator Studio

Your AI content studio, customised to you. Record your voice or a take; get a finished, branded video,
a carousel, a cover and a posting pack, with every render checked before you see it.

## Skills
| Skill | Say | You get |
|-------|-----|---------|
| setup | "set up my studio" | your studio folder: AGENTS.md, brand kit, voice, content system, taste notes |
| plan | "plan a post about ..." / "batch day" | titles, hooks, script, beat plan, facts with sources, one CTA |
| voice-video | "make a reel from my recording" | captioned vertical video with a designed cover |
| camera-video | "edit my take" | cuts you approve, cold open, captions, b-roll with sources |
| long-video | "make clips from my long video" | chapters, captions, description, 2 vertical clips |
| carousel | "turn this into a carousel" | PNG slides and a PDF in your brand |
| covers | "make the thumbnail" | frame-0 cover, YouTube thumbnail, AI image prompt |
| review | "check the video" | frames, loudness, final-file check, safe zones, report |
| posting | "posting pack" / "it's published" | per-platform text within limits, upload checklist, post log |
| ai-voice | "clone my voice" | a tested, licensed, labelled AI voice route |

## Scripts (Python + ffmpeg)
`doctor.py` tools and updates · `new_post.py` post folder · `transcribe.py` word timing · `captions.py` SRT and styled ASS (highlight, card, word; right-to-left safe) · `render_reel.py` vertical or 16:9 render with cover and handle · `measure_audio.py` LUFS and true peak · `level_audio.py` loudness target · `trim_silence.py` pause report and trim · `cut_clip.py` vertical clips from 16:9 · `frames.py` frames and contact sheet · `final_check.py` black, freeze, silence, size, peak · `contrast.py` WCAG · `safezone.py` platform UI overlay · `carousel.py` slides to PNG and PDF · `pack.py` posting pack and post log.

Run the smoke test: `bash tests/run_tests.sh`.

## Customise
Everything that is yours lives in your studio folder:
- `studio/brand.json` colours, fonts, sizes, caption style, handle, platforms, post time
- `studio/voice.md`, `studio/content-system.md`, `studio/taste.md`, `studio/learnings.md`
- Change the carousel look by copying `templates/carousel/slide.html` into a post folder.
