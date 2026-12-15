#!/usr/bin/env python3
"""Level audio to a loudness target with two-pass loudnorm.

Use it for GENERATED audio (AI voice, music-free mixes). A recorded human voice is kept as recorded
unless the creator chooses otherwise: levelling is a taste decision, so the skills ask first.

Usage: python3 level_audio.py IN OUT [--lufs -14] [--tp -1.0]
"""
import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _common import die, need  # noqa: E402
from measure_audio import measure  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("inp")
    ap.add_argument("out")
    ap.add_argument("--lufs", type=float, default=-14.0)
    ap.add_argument("--tp", type=float, default=-1.0)
    a = ap.parse_args()
    need("ffmpeg")
    first = f"loudnorm=I={a.lufs}:TP={a.tp}:LRA=11:print_format=json"
    p = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", a.inp, "-af", first, "-f", "null", "-"],
                       capture_output=True, text=True)
    m = re.search(r"\{[^{}]*\"input_i\"[^{}]*\}", p.stderr, re.S)
    if not m:
        die("loudnorm analysis failed")
    s = json.loads(m.group(0))
    second = (f"loudnorm=I={a.lufs}:TP={a.tp}:LRA=11:measured_I={s['input_i']}:measured_TP={s['input_tp']}:"
              f"measured_LRA={s['input_lra']}:measured_thresh={s['input_thresh']}:offset={s['target_offset']}:"
              "linear=true,aresample=48000")
    q = subprocess.run(["ffmpeg", "-hide_banner", "-y", "-i", a.inp, "-af", second, "-ar", "48000", a.out],
                       capture_output=True, text=True)
    if q.returncode:
        die(q.stderr[-800:])
    r = measure(a.out)
    print(f"{a.out}: {r['integratedLufs']} LUFS, true peak {r['truePeakDbtp']} dBTP")
    if r["truePeakDbtp"] is not None and r["truePeakDbtp"] > a.tp + 0.2:
        print("warning: true peak is above target; lower --lufs by 1 and run again", file=sys.stderr)


if __name__ == "__main__":
    main()
