#!/usr/bin/env python3
"""Find long pauses in a take and (only when asked) remove them.

Default is REPORT ONLY: it lists every pause longer than --min seconds so the creator decides.
With --apply it writes a new file with each long pause shortened to --keep seconds (originals untouched).

Usage:
  python3 trim_silence.py take.wav                    # report
  python3 trim_silence.py take.mov --apply out.mov    # shorten pauses (audio and video together)
Options: --min 0.6  --keep 0.25  --noise -35
"""
import argparse
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _common import duration, has_video, need, run  # noqa: E402


def pauses(path, noise, min_s):
    p = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", path, "-af",
                        f"silencedetect=noise={noise}dB:d={min_s}", "-f", "null", "-"], capture_output=True, text=True)
    s = [float(x) for x in re.findall(r"silence_start: (-?[\d.]+)", p.stderr)]
    e = [float(x) for x in re.findall(r"silence_end: (-?[\d.]+)", p.stderr)]
    total = duration(path)
    return [(max(0.0, a), b) for a, b in zip(s, e + [total] * (len(s) - len(e)))]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("inp")
    ap.add_argument("--apply")
    ap.add_argument("--min", type=float, default=0.6)
    ap.add_argument("--keep", type=float, default=0.25)
    ap.add_argument("--noise", type=float, default=-35)
    a = ap.parse_args()
    need("ffmpeg")
    ps = pauses(a.inp, a.noise, a.min)
    total = duration(a.inp)
    saved = sum(max(0.0, (b - x) - a.keep) for x, b in ps)
    for i, (x, b) in enumerate(ps, 1):
        print(f"{i:3}. {x:7.2f}s to {b:7.2f}s  ({b-x:.2f}s)")
    print(f"{len(ps)} pauses over {a.min}s; shortening them to {a.keep}s would save {saved:.1f}s of {total:.1f}s")
    if not a.apply:
        return
    keep, cur = [], 0.0
    for x, b in ps:
        cut_a, cut_b = x + a.keep / 2, b - a.keep / 2
        if cut_b > cut_a:
            keep.append((cur, cut_a))
            cur = cut_b
    keep.append((cur, total))
    video = has_video(a.inp)
    parts, labels = [], []
    for i, (x, b) in enumerate(keep):
        if video:
            parts.append(f"[0:v]trim={x:.3f}:{b:.3f},setpts=PTS-STARTPTS[v{i}];")
            labels.append(f"[v{i}]")
        parts.append(f"[0:a]atrim={x:.3f}:{b:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.01,afade=t=out:st={max(0,b-x-0.01):.3f}:d=0.01[a{i}];")
        labels.append(f"[a{i}]")
    n = len(keep)
    concat = "".join(labels) + f"concat=n={n}:v={1 if video else 0}:a=1" + ("[v][a]" if video else "[a]")
    cmd = ["ffmpeg", "-hide_banner", "-y", "-i", a.inp, "-filter_complex", "".join(parts) + concat]
    cmd += (["-map", "[v]", "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p"] if video else []) + ["-map", "[a]", a.apply]
    run(cmd)
    print(f"{a.apply}: {duration(a.apply):.2f}s (was {total:.2f}s)")


if __name__ == "__main__":
    main()
