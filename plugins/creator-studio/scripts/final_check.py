#!/usr/bin/env python3
"""Final-file check before anything is delivered: decodes, frame size, fps, black frames, freezes,
silent gaps, loudness and true peak. Prints PASS, WARN or FAIL lines and exits 1 on any FAIL.

Usage: python3 final_check.py VIDEO [--expect 1080x1920] [--lufs -14] [--tp -1.0] [--json]
"""
import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _common import need, probe  # noqa: E402
from measure_audio import measure  # noqa: E402


def detect(video, filt, stream="v"):
    p = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", video, "-map", f"0:{stream}:0",
                        "-vf" if stream == "v" else "-af", filt, "-f", "null", "-"], capture_output=True, text=True)
    return p.returncode, p.stderr


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("video")
    ap.add_argument("--expect")
    ap.add_argument("--lufs", type=float)
    ap.add_argument("--tp", type=float, default=-1.0)
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    need("ffmpeg")
    res = []

    def add(level, check, detail):
        res.append({"level": level, "check": check, "detail": detail})
    info = probe(a.video)
    vs = [s for s in info["streams"] if s["codec_type"] == "video"]
    au = [s for s in info["streams"] if s["codec_type"] == "audio"]
    dur = float(info["format"]["duration"])
    if not vs:
        add("FAIL", "video stream", "none")
    else:
        v = vs[0]
        size = f"{v['width']}x{v['height']}"
        add("PASS" if not a.expect or a.expect == size else "FAIL", "frame size", size)
        num, den = map(int, v.get("avg_frame_rate", "0/1").split("/"))
        fps = num / den if den else 0
        add("PASS" if 23 <= fps <= 61 else "WARN", "fps", f"{fps:.2f}")
        add("PASS" if v.get("pix_fmt") == "yuv420p" else "WARN", "pixel format", v.get("pix_fmt"))
        add("PASS" if v.get("codec_name") in ("h264", "hevc") else "WARN", "codec", v.get("codec_name"))
        code, err = detect(a.video, "blackdetect=d=0.25:pix_th=0.06")
        blacks = re.findall(r"black_start:([\d.]+) black_end:([\d.]+)", err)
        add("PASS" if code == 0 else "FAIL", "decodes cleanly", "ok" if code == 0 else err[-300:])
        add("WARN" if blacks else "PASS", "black frames", ", ".join(f"{float(s):.2f}-{float(e):.2f}s" for s, e in blacks) or "none")
        _, err = detect(a.video, "freezedetect=n=0.003:d=2.5")
        fr = re.findall(r"freeze_start: ([\d.]+)", err)
        add("WARN" if fr else "PASS", "frozen picture over 2.5 s", ", ".join(f"{float(x):.2f}s" for x in fr) or "none")
    if not au:
        add("FAIL", "audio stream", "none")
    else:
        _, err = detect(a.video, "silencedetect=noise=-50dB:d=1.5", "a")
        sil = re.findall(r"silence_start: ([\d.]+)", err)
        add("WARN" if sil else "PASS", "silent gaps over 1.5 s", ", ".join(f"{float(x):.2f}s" for x in sil) or "none")
        m = measure(a.video)
        lvl = "PASS"
        if a.lufs is not None and m["integratedLufs"] is not None and abs(m["integratedLufs"] - a.lufs) > 1.0:
            lvl = "WARN"
        add(lvl, "loudness", f"{m['integratedLufs']} LUFS")
        tp = m["truePeakDbtp"]
        add("PASS" if tp is not None and tp <= a.tp + 0.1 else "FAIL", "true peak", f"{tp} dBTP (max {a.tp})")
    add("PASS", "duration", f"{dur:.2f} s")
    if a.json:
        print(json.dumps(res, indent=2))
    else:
        for r in res:
            print(f"{r['level']:4}  {r['check']}: {r['detail']}")
    return 1 if any(r["level"] == "FAIL" for r in res) else 0


if __name__ == "__main__":
    sys.exit(main())
