#!/usr/bin/env python3
"""WCAG contrast check for the brand colours (text must reach 4.5:1 on settled frames).

Usage:
  python3 contrast.py                       # every text colour against every surface in brand.json
  python3 contrast.py "#FFFFFF" "#3D8BFF"   # one pair
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _common import hex_to_rgb, load_brand  # noqa: E402


def lum(h):
    def ch(c):
        c = c / 255
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = hex_to_rgb(h)
    return 0.2126 * ch(r) + 0.7152 * ch(g) + 0.0722 * ch(b)


def ratio(a, b):
    la, lb = sorted([lum(a), lum(b)], reverse=True)
    return (la + 0.05) / (lb + 0.05)


def main():
    if len(sys.argv) == 3:
        r = ratio(sys.argv[1], sys.argv[2])
        print(f"{r:.2f}:1 {'PASS' if r >= 4.5 else 'FAIL'}")
        return 0 if r >= 4.5 else 1
    brand = load_brand()
    c = brand["colors"]
    need_min = brand.get("contrastMin", 4.5)
    fails = 0
    for fg in ["text", "muted", "highlight", "accent"]:
        for bg in ["background", "surface"]:
            if fg in c and bg in c:
                r = ratio(c[fg], c[bg])
                ok = r >= need_min
                fails += not ok
                print(f"{'PASS' if ok else 'FAIL'}  {fg} {c[fg]} on {bg} {c[bg]}: {r:.2f}:1")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
