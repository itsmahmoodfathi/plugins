#!/usr/bin/env python3
"""Cut a vertical clip from a long 16:9 video.

Usage: python3 cut_clip.py LONG.mp4 START END OUT.mp4 [--mode crop|blur] [--x 0.5]
  crop: fills 9:16 by cropping around --x (0 = left edge, 0.5 = centre, 1 = right); best for one person.
  blur: keeps the whole 16:9 frame in the middle over a blurred copy; best for screens and two people.
Times accept seconds or mm:ss. Burn captions afterwards with render_reel.py --video OUT.mp4 --ass ...
"""
import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _common import load_brand, need, run  # noqa: E402


def secs(t):
    parts = [float(x) for x in str(t).split(":")]
    s = 0.0
    for p in parts:
        s = s * 60 + p
    return s


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("src")
    ap.add_argument("start")
    ap.add_argument("end")
    ap.add_argument("out")
    ap.add_argument("--mode", choices=["crop", "blur"], default="crop")
    ap.add_argument("--x", type=float, default=0.5)
    a = ap.parse_args()
    need("ffmpeg")
    v = load_brand()["video"]
    W, H = v["width"], v["height"]
    s, e = secs(a.start), secs(a.end)
    if a.mode == "crop":
        vf = f"scale=-2:{H},crop={W}:{H}:(in_w-{W})*{a.x}:0,setsar=1"
        fc = ["-vf", vf]
    else:
        fc = ["-filter_complex",
              f"[0:v]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},boxblur=30:2[bg];"
              f"[0:v]scale={W}:-2[fg];[bg][fg]overlay=0:(H-h)/2,setsar=1[v]", "-map", "[v]", "-map", "0:a?"]
    run(["ffmpeg", "-hide_banner", "-y", "-ss", f"{s}", "-i", a.src, "-t", f"{e - s:.3f}", *fc,
         "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", a.out])
    print(a.out)


if __name__ == "__main__":
    main()
