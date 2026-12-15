#!/usr/bin/env python3
"""Draw the platform UI safe zones over a frame so you can see if text sits under buttons or captions.

Usage: python3 safezone.py FRAME.png OUT.png [--platform reels|tiktok|shorts|all]
Zones come from references/safe-zones.json (approximate defaults for 1080x1920). Replace them with
measurements from your own phone screenshots for exact results.
"""
import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _common import PLUGIN_ROOT, need, probe, run  # noqa: E402

COLORS = {"reels": "red", "tiktok": "cyan", "shorts": "yellow"}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("frame")
    ap.add_argument("out")
    ap.add_argument("--platform", default="all")
    ap.add_argument("--zones", default=str(PLUGIN_ROOT / "references" / "safe-zones.json"))
    a = ap.parse_args()
    need("ffmpeg")
    zones = json.loads(Path(a.zones).read_text())["vertical_1080x1920"]
    st = [s for s in probe(a.frame)["streams"] if s["codec_type"] == "video"][0]
    sx, sy = st["width"] / 1080, st["height"] / 1920
    boxes = []
    for name, z in zones.items():
        if name.startswith("_") or (a.platform != "all" and name != a.platform):
            continue
        col = COLORS.get(name, "white")
        W, H = st["width"], st["height"]
        top, bottom, left, right = (int(z["top"] * sy), int(z["bottom"] * sy), int(z["left"] * sx), int(z["right"] * sx))
        boxes += [f"drawbox=x=0:y=0:w={W}:h={top}:color={col}@0.25:t=fill",
                  f"drawbox=x=0:y={H-bottom}:w={W}:h={bottom}:color={col}@0.25:t=fill",
                  f"drawbox=x={W-right}:y={top}:w={right}:h={H-top-bottom}:color={col}@0.25:t=fill"]
        if left:
            boxes.append(f"drawbox=x=0:y={top}:w={left}:h={H-top-bottom}:color={col}@0.25:t=fill")
    run(["ffmpeg", "-hide_banner", "-y", "-i", a.frame, "-vf", ",".join(boxes) or "null", a.out])
    print(a.out)


if __name__ == "__main__":
    main()
