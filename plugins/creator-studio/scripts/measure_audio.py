#!/usr/bin/env python3
"""Measure loudness of any audio or video file (EBU R128).

Usage: python3 measure_audio.py FILE [--json]
Prints integrated loudness (LUFS), true peak (dBTP), loudness range (LU) and the loudest 3 s window.
"""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _common import die, need  # noqa: E402
import subprocess  # noqa: E402


def measure(path):
    need("ffmpeg")
    p = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(path), "-map", "a:0",
                        "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True)
    err = p.stderr
    if "Summary:" not in err:
        die(f"no audio stream measured in {path}")
    summary = err.split("Summary:")[-1]
    def grab(label):
        m = re.search(label + r":\s+(-?[\d.]+|-inf)", summary)
        return None if not m or m.group(1) == "-inf" else float(m.group(1))
    shorts = [float(x) for x in re.findall(r" S:\s*(-?[\d.]+)", err)]
    return {
        "file": str(path),
        "integratedLufs": grab(r"I"),
        "truePeakDbtp": grab(r"Peak"),
        "loudnessRangeLu": grab(r"LRA"),
        "loudestShortTermLufs": max(shorts) if shorts else None,
    }


def main():
    if len(sys.argv) < 2:
        die(__doc__)
    r = measure(sys.argv[1])
    if "--json" in sys.argv:
        print(json.dumps(r, indent=2))
    else:
        print(f"{r['file']}\n  integrated {r['integratedLufs']} LUFS | true peak {r['truePeakDbtp']} dBTP | "
              f"range {r['loudnessRangeLu']} LU | loudest 3 s {r['loudestShortTermLufs']} LUFS")


if __name__ == "__main__":
    main()
