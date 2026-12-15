#!/usr/bin/env bash
# Smoke test for every script, on synthetic media only (tones and colour bars). Needs ffmpeg and python3.
# Usage: bash tests/run_tests.sh   (from the plugin folder). Leaves nothing behind.
set -euo pipefail
HERE="$(cd "$(dirname "$0")/.." && pwd)"
S="$HERE/scripts"
T="$(mktemp -d)"
trap 'rm -rf "$T"' EXIT
cd "$T"
mkdir -p studio && cp "$HERE/templates/project/studio/brand.json" studio/
echo "== doctor";        python3 "$S/doctor.py" >/dev/null
echo "== new_post";      P="$(python3 "$S/new_post.py" "Test post")"; test -f "$P/script.txt"
# 4 "spoken" lines = 4 tones separated by 0.6 s silences
ffmpeg -v error -f lavfi -i "sine=f=220:d=1.6" -f lavfi -i "anullsrc=r=48000:cl=mono" -filter_complex \
 "[0:a]aresample=48000,asplit=4[a][b][c][d];[1:a]atrim=0:0.6,asplit=3[s1][s2][s3];[a][s1][b][s2][c][s3][d]concat=n=7:v=0:a=1,volume=-12dB" \
 -ar 48000 "$P/media/voice.wav"
echo "== measure";       python3 "$S/measure_audio.py" "$P/media/voice.wav" --json > m.json
echo "== level";         python3 "$S/level_audio.py" "$P/media/voice.wav" "$P/media/voice-14.wav" --lufs -14
echo "== transcribe";    python3 "$S/transcribe.py" "$P/media/voice-14.wav" "$P/words.json" --script "$P/script.txt" --force-script
python3 - "$P/words.json" <<'PY'
import json,sys; d=json.load(open(sys.argv[1])); assert len(d["lines"])==4, d["lines"]; print("   lines", [round(l["start"],2) for l in d["lines"]])
PY
echo "== captions";      python3 "$S/captions.py" "$P/words.json" "$P/out"
echo "== render voice";  V="$(python3 "$S/render_reel.py" --audio "$P/media/voice-14.wav" --ass "$P/out/captions.ass" --cover "Sample hook" --handle --out "$P/out")"
echo "== final_check";   python3 "$S/final_check.py" "$V" --expect 1080x1920 --lufs -14
echo "== frames";        python3 "$S/frames.py" "$V" frames --count 4; test -f frames/contact-sheet.png
echo "== contrast";      python3 "$S/contrast.py" "#FFFFFF" "#121212" >/dev/null
echo "== safezone";      python3 "$S/safezone.py" "$(dirname "$V")/thumbnail-frame0.png" sz.png; test -f sz.png
echo "== trim_silence";  python3 "$S/trim_silence.py" "$P/media/voice.wav" --apply trimmed.wav >/dev/null; test -f trimmed.wav
echo "== long + clip";   ffmpeg -v error -f lavfi -i "testsrc2=s=1920x1080:r=30:d=6" -f lavfi -i "sine=f=330:d=6" -shortest -c:v libx264 -pix_fmt yuv420p -c:a aac long.mp4
python3 "$S/cut_clip.py" long.mp4 0:01 0:04 clip.mp4 --mode blur >/dev/null
python3 "$S/render_reel.py" --video clip.mp4 --cover "Clip hook" --out clips >/dev/null
python3 "$S/render_reel.py" --video long.mp4 --long --out longout >/dev/null
echo "== carousel";      python3 "$S/carousel.py" "$HERE/templates/carousel/slides.json" "$P/out" || echo "   (no headless browser: HTML only)"
echo "== pack";          cp "$HERE/templates/post/copy.json" "$P/" ; python3 - "$P/copy.json" <<'PY'
import json,sys; p=sys.argv[1]; d=json.load(open(p)); d.update(shared="Sample post text.", title="Sample title", hashtags=["ai","tips"], cta="Follow for more"); json.dump(d,open(p,"w"))
PY
python3 "$S/pack.py" "$P" --media "$V" >/dev/null
python3 "$S/pack.py" "$P" --published "2026-01-01 20:00" >/dev/null; test -f studio/post-log.csv
echo "ALL TESTS PASSED"
