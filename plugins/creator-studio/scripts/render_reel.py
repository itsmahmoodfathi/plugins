#!/usr/bin/env python3
"""Render a finished vertical (or 16:9) video with ffmpeg only: no editor, no Remotion needed.

Inputs (one of):
  --audio voice.wav           voice-only video on the brand background (or --background image/video)
  --video take.mov            camera take, centre-cropped to the frame
Plus:
  --ass captions.ass          from captions.py (optional)
  --cover "Six word hook"     designed cover text on frame 0, inside the opening (never a prepended frame)
  --cover-seconds 2.5         how long the cover title stays
  --handle                    show the brand handle small in a corner the whole video
  --long                      16:9 using brand video.longWidth x longHeight
Output: OUTDIR/vNNN/final.mp4 and thumbnail-frame0.png (the exact first frame). Earlier versions are kept.

Usage: python3 render_reel.py --audio media/voice.wav --ass out/captions.ass --cover "Hook" --out posts/001-x/out
"""
import argparse
import json
import shutil
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _common import ass_color, die, duration, load_brand, need, next_version_dir, run  # noqa: E402


def overlay_ass(brand, W, H, base_ass, cover, cover_s, handle, dur):
    c = brand["colors"]
    f = brand.get("fonts", {})
    vertical = H > W
    title_size = int((96 if vertical else 84) * (H / (1920 if vertical else 1080)))
    handle_size = int(34 * (H / (1920 if vertical else 1080)))
    styles = [
        f"Style: Cover,{f.get('heading','Sans')},{title_size},{ass_color(c['text'])},{ass_color(c['highlight'])},"
        f"{ass_color(c['background'])},{ass_color(c['background'],0x40)},1,0,0,0,100,100,0,0,3,18,0,8,"
        f"{int(W*0.08)},{int(W*0.08)},{int(H*(0.17 if vertical else 0.12))},1",
        f"Style: Handle,{f.get('body','Sans')},{handle_size},{ass_color(c['muted'])},{ass_color(c['muted'])},"
        f"{ass_color(c['background'])},{ass_color(c['background'],0x80)},0,0,0,0,100,100,0,0,1,2,0,7,"
        f"{int(W*0.06)},{int(W*0.06)},{int(H*(0.06 if vertical else 0.05))},1",
    ]

    def t(x):
        cs = int(round(x * 100))
        h, cs = divmod(cs, 360000)
        m, cs = divmod(cs, 6000)
        s, cs = divmod(cs, 100)
        return f"{h}:{m:02d}:{s:02d}.{cs:02d}"
    events = []
    if cover:
        events.append(f"Dialogue: 1,{t(0)},{t(cover_s)},Cover,,0,0,0,,{{\\fad(0,250)}}{cover}")
    if handle and brand.get("handle"):
        events.append(f"Dialogue: 1,{t(0)},{t(dur)},Handle,,0,0,0,,{brand['handle']}")
    if base_ass:
        txt = Path(base_ass).read_text(encoding="utf-8")
        head, _, ev = txt.partition("[Events]")
        style_lines = "\n".join(styles)
        head = head.replace("[V4+ Styles]\n", "[V4+ Styles]\n", 1)
        head = head.rstrip() + "\n" + style_lines + "\n\n"
        return head + "[Events]" + ev.rstrip() + "\n" + "\n".join(events) + "\n"
    return f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
{chr(10).join(styles)}

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
{chr(10).join(events)}
"""


def main():
    ap = argparse.ArgumentParser()
    src = ap.add_mutually_exclusive_group(required=True)
    src.add_argument("--audio")
    src.add_argument("--video")
    ap.add_argument("--background", help="image or video behind a voice-only render")
    ap.add_argument("--ass")
    ap.add_argument("--cover")
    ap.add_argument("--cover-seconds", type=float, default=2.5)
    ap.add_argument("--handle", action="store_true")
    ap.add_argument("--long", action="store_true")
    ap.add_argument("--brand")
    ap.add_argument("--out", required=True, help="folder that receives vNNN/")
    ap.add_argument("--crf", type=int, default=18)
    a = ap.parse_args()
    need("ffmpeg")
    brand = load_brand(explicit=a.brand)
    v = brand["video"]
    W, H = (v["longWidth"], v["longHeight"]) if a.long else (v["width"], v["height"])
    fps = v.get("fps", 30)
    main_in = a.audio or a.video
    dur = duration(main_in)
    outdir = next_version_dir(a.out)
    tmp = Path(tempfile.mkdtemp())
    ass_path = tmp / "overlay.ass"
    ass_path.write_text(overlay_ass(brand, W, H, a.ass, a.cover, a.cover_seconds, a.handle, dur), encoding="utf-8")
    ass_arg = str(ass_path).replace("\\", "/").replace(":", r"\:")
    fit = f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},setsar=1,fps={fps}"
    cmd = ["ffmpeg", "-hide_banner", "-y"]
    if a.video:
        cmd += ["-i", a.video]
        vf = f"[0:v]{fit},ass='{ass_arg}'[v]"
        amap = "0:a?"
    else:
        if a.background:
            is_img = Path(a.background).suffix.lower() in {".png", ".jpg", ".jpeg", ".webp"}
            cmd += (["-loop", "1"] if is_img else ["-stream_loop", "-1"]) + ["-i", a.background]
        else:
            cmd += ["-f", "lavfi", "-i", f"color=c={brand['colors']['background']}:s={W}x{H}:r={fps}"]
        cmd += ["-i", a.audio]
        vf = f"[0:v]{fit},ass='{ass_arg}'[v]"
        amap = "1:a"
    cmd += ["-filter_complex", vf, "-map", "[v]", "-map", amap, "-t", f"{dur:.3f}",
            "-c:v", "libx264", "-preset", "medium", "-crf", str(a.crf), "-pix_fmt", "yuv420p",
            "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", str(outdir / "final.mp4")]
    run(cmd)
    run(["ffmpeg", "-hide_banner", "-y", "-i", str(outdir / "final.mp4"), "-frames:v", "1",
         str(outdir / "thumbnail-frame0.png")])
    shutil.copy(ass_path, outdir / "overlay.ass")
    (outdir / "render.json").write_text(json.dumps({k: getattr(a, k) for k in vars(a)} | {"size": f"{W}x{H}"},
                                                   indent=2), encoding="utf-8")
    print(outdir / "final.mp4")


if __name__ == "__main__":
    main()
