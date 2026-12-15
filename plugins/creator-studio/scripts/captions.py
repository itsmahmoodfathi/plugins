#!/usr/bin/env python3
"""Captions from words.json: an .srt file for platforms and a styled .ass file to burn into video.

Usage: python3 captions.py words.json OUTDIR [--brand studio/brand.json] [--size WxH] [--mode highlight|card|word]
Writes OUTDIR/captions.srt and OUTDIR/captions.ass. Style (font, size, colours, margins) comes from brand.json.
Modes: highlight = card with the spoken word coloured (default for left-to-right languages)
       card      = plain card, no colour change (default for right-to-left languages)
       word      = one big word at a time, in the highlight colour
Right-to-left (Arabic, Persian, Hebrew): libass breaks word order when a colour tag sits inside a line,
so highlight mode is replaced by card mode; word mode is safe for every language.
"""
import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _common import ass_color, load_brand  # noqa: E402


def ts_srt(t):
    ms = int(round(t * 1000))
    h, ms = divmod(ms, 3600000)
    m, ms = divmod(ms, 60000)
    s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def ts_ass(t):
    cs = int(round(t * 100))
    h, cs = divmod(cs, 360000)
    m, cs = divmod(cs, 6000)
    s, cs = divmod(cs, 100)
    return f"{h}:{m:02d}:{s:02d}.{cs:02d}"


def chunks(words, per_line, max_lines):
    """Group words into caption cards; never cross a script line, never split a word."""
    cards, cur = [], []
    cap = per_line * max_lines
    for w in words:
        if cur and (len(cur) >= cap or w.get("line") != cur[-1].get("line")):
            cards.append(cur)
            cur = []
        cur.append(w)
    if cur:
        cards.append(cur)
    return cards


def layout(card, per_line):
    rows = [card[i:i + per_line] for i in range(0, len(card), per_line)]
    return rows


def esc(t):
    return t.replace("{", "(").replace("}", ")").replace("\n", " ")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("words")
    ap.add_argument("outdir")
    ap.add_argument("--brand")
    ap.add_argument("--size", help="WxH, default from brand video size")
    ap.add_argument("--mode", choices=["highlight", "card", "word"])
    a = ap.parse_args()
    brand = load_brand(explicit=a.brand)
    doc = json.loads(Path(a.words).read_text(encoding="utf-8"))
    words = doc["words"]
    cap = brand.get("captions", {})
    per_line, max_lines = cap.get("maxWordsPerLine", 4), cap.get("maxLines", 2)
    W, H = (map(int, a.size.lower().split("x")) if a.size else
            (brand["video"]["width"], brand["video"]["height"]))
    out = Path(a.outdir)
    out.mkdir(parents=True, exist_ok=True)
    rtl = brand.get("direction") == "rtl"
    mode = a.mode or ("card" if rtl else "highlight")
    if mode == "highlight" and rtl:
        print("note: right-to-left text: using card mode (inline colour breaks word order)", file=sys.stderr)
        mode = "card"
    cards = chunks(words, per_line, max_lines)
    up = cap.get("uppercase", False)

    def txt(w):
        return w["word"].upper() if up else w["word"]

    # SRT: one block per card
    srt = []
    for i, c in enumerate(cards, 1):
        rows = layout(c, per_line)
        srt.append(f"{i}\n{ts_srt(c[0]['start'])} --> {ts_srt(c[-1]['end'])}\n" +
                   "\n".join(" ".join(txt(w) for w in r) for r in rows) + "\n")
    (out / "captions.srt").write_text("\n".join(srt), encoding="utf-8")

    colors = brand["colors"]
    active = colors.get(cap.get("activeWordColor", "highlight"), colors.get("accent"))
    scale = H / 1920 if W < H else H / 1080
    size = int(cap.get("fontSize", 72) * (scale if W < H else 0.75 * scale))
    margin_v = int(cap.get("marginBottom", 560) * (H / 1920)) if W < H else int(90 * scale)
    font = brand.get("fonts", {}).get("body", "Sans")
    head = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,{font},{size},{ass_color(colors['text'])},{ass_color(active)},{ass_color(colors['background'])},{ass_color(colors['background'], 0x60)},1,0,0,0,100,100,0,0,1,{cap.get('outline', 4)},0,2,{int(W*0.08)},{int(W*0.08)},{margin_v},1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    events = []
    for c in cards:
        rows = layout(c, per_line)
        flat = [w for r in rows for w in r]
        if mode == "word":
            for k, w in enumerate(c):
                end = c[k + 1]["start"] if k + 1 < len(c) else w["end"]
                events.append(f"Dialogue: 0,{ts_ass(w['start'])},{ts_ass(max(end, w['start'] + 0.05))},Cap,,0,0,0,,"
                              f"{{\\c{ass_color(active)}\\fscx130\\fscy130}}{esc(txt(w))}")
            continue
        if mode == "card":
            text = r"\N".join(" ".join(esc(txt(w)) for w in r) for r in rows)
            events.append(f"Dialogue: 0,{ts_ass(c[0]['start'])},{ts_ass(c[-1]['end'])},Cap,,0,0,0,,{text}")
            continue
        for k, w in enumerate(flat):
            end = flat[k + 1]["start"] if k + 1 < len(flat) else c[-1]["end"]
            parts, idx = [], 0
            for r in rows:
                seg = []
                for ww in r:
                    t = esc(txt(ww))
                    seg.append(f"{{\\c{ass_color(active)}}}{t}{{\\c{ass_color(colors['text'])}}}" if idx == k else t)
                    idx += 1
                parts.append(" ".join(seg))
            start, stop = ts_ass(w["start"]), ts_ass(max(end, w["start"] + 0.05))
            events.append(f"Dialogue: 0,{start},{stop},Cap,,0,0,0,," + r"\N".join(parts))
    (out / "captions.ass").write_text(head + "\n".join(events) + "\n", encoding="utf-8")
    print(f"{out/'captions.srt'} and {out/'captions.ass'}: {len(cards)} cards, {len(words)} words")


if __name__ == "__main__":
    main()
