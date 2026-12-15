#!/usr/bin/env python3
"""Extract frames to LOOK at a render (the only honest check of a video).

Usage:
  python3 frames.py VIDEO OUTDIR                 # 12 evenly spaced frames + contact sheet
  python3 frames.py VIDEO OUTDIR --at 0 1.5 7.2  # exact seconds
  python3 frames.py VIDEO OUTDIR --every 2       # one frame every 2 s
Writes OUTDIR/frame-<seconds>.png and OUTDIR/contact-sheet.png.
"""
import argparse
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _common import duration, need, run  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("video")
    ap.add_argument("outdir")
    ap.add_argument("--at", nargs="*", type=float)
    ap.add_argument("--every", type=float)
    ap.add_argument("--count", type=int, default=12)
    a = ap.parse_args()
    need("ffmpeg")
    d = duration(a.video)
    out = Path(a.outdir)
    out.mkdir(parents=True, exist_ok=True)
    if a.at:
        times = a.at
    elif a.every:
        times = [round(i * a.every, 3) for i in range(int(d // a.every) + 1)]
    else:
        times = [round(d * i / a.count, 3) for i in range(a.count)]
    times = [min(t, max(0.0, d - 0.05)) for t in times]
    paths = []
    for t in times:
        p = out / f"frame-{t:07.2f}.png"
        run(["ffmpeg", "-hide_banner", "-y", "-ss", f"{t}", "-i", a.video, "-frames:v", "1", str(p)])
        paths.append(p)
    cols = min(4, len(paths))
    rows = math.ceil(len(paths) / cols)
    inputs = []
    for p in paths:
        inputs += ["-i", str(p)]
    scaled = "".join(f"[{i}:v]scale=360:-2,drawtext=text='{times[i]:.2f}s':x=10:y=10:fontsize=28:fontcolor=white:box=1:boxcolor=black@0.6[s{i}];"
                     for i in range(len(paths)))
    pads = "".join(f"[s{i}]" for i in range(len(paths)))
    w0 = 360
    try:
        import json
        import subprocess
        info = json.loads(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                                          "stream=width,height", "-of", "json", str(paths[0])],
                                         capture_output=True, text=True).stdout)["streams"][0]
        first_h = int(round(info["height"] * w0 / info["width"] / 2) * 2)
    except Exception:
        first_h = 640
    layout = "|".join(f"{(i % cols) * w0}_{(i // cols) * first_h}" for i in range(len(paths)))
    if len(paths) == 1:
        filt = scaled + f"{pads}null[o]"
    else:
        filt = scaled + f"{pads}xstack=inputs={len(paths)}:layout={layout}:fill=black[o]"
    run(["ffmpeg", "-hide_banner", "-y", *inputs, "-filter_complex", filt, "-map", "[o]", "-frames:v", "1",
         str(out / "contact-sheet.png")])
    print(f"{len(paths)} frames and {out/'contact-sheet.png'}")


if __name__ == "__main__":
    main()
