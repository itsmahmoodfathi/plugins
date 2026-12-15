#!/usr/bin/env python3
"""Word-timed transcript (words.json) from a voice or video file.

Backends, best first, used when installed:
  faster-whisper  (pip install faster-whisper)
  openai-whisper  (pip install openai-whisper)
  --script FILE   no AI model: spreads the approved script over the detected speech (rough timing,
                  good enough for line captions; check the result).

Usage:
  python3 transcribe.py AUDIO OUT.json [--model small] [--language en] [--script script.txt]
Output: {"backend": ..., "words": [{"word", "start", "end", "line"}], "lines": [...]}
When --script is given with a Whisper backend, the caption text still comes from the script
(the model only supplies timing), so a dialect or a technical term is never rewritten.
"""
import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _common import die, duration, need  # noqa: E402


def read_script(path):
    lines = []
    for raw in Path(path).read_text(encoding="utf-8").splitlines():
        s = raw.strip()
        if s and not s.startswith("#"):
            lines.append(s)
    return lines


def speech_segments(audio, noise_db=-35, min_sil=0.30):
    need("ffmpeg")
    p = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(audio), "-af",
                        f"silencedetect=noise={noise_db}dB:d={min_sil}", "-f", "null", "-"],
                       capture_output=True, text=True)
    total = duration(audio)
    starts = [float(x) for x in re.findall(r"silence_start: (-?[\d.]+)", p.stderr)]
    ends = [float(x) for x in re.findall(r"silence_end: (-?[\d.]+)", p.stderr)]
    segs, cur = [], 0.0
    for s, e in zip(starts, ends + [total] * (len(starts) - len(ends))):
        if s - cur > 0.15:
            segs.append([max(0.0, cur), s])
        cur = e
    if total - cur > 0.15:
        segs.append([cur, total])
    return segs


def spread(lines, segs):
    """Map script lines onto speech segments, then words inside each line by character length."""
    words = []
    if not segs:
        die("no speech found; check the file or lower the silence threshold")
    if len(segs) != len(lines):
        # merge or split proportionally: lay all lines across total speech time by character weight
        speech = [(a, b) for a, b in segs]
        total_speech = sum(b - a for a, b in speech)
        weights = [max(1, len(l)) for l in lines]
        wsum = sum(weights)
        line_spans, t_cursor = [], 0.0
        for w in weights:
            line_spans.append((t_cursor, t_cursor + total_speech * w / wsum))
            t_cursor += total_speech * w / wsum

        def to_clock(x):
            acc = 0.0
            for a, b in speech:
                if x <= acc + (b - a):
                    return a + (x - acc)
                acc += b - a
            return speech[-1][1]
        segs = [[to_clock(a), to_clock(b)] for a, b in line_spans]
    for li, (line, (a, b)) in enumerate(zip(lines, segs)):
        toks = line.split()
        weights = [len(t) + 1 for t in toks]
        wsum = sum(weights)
        t = a
        for tok, w in zip(toks, weights):
            d = (b - a) * w / wsum
            words.append({"word": tok, "start": round(t, 3), "end": round(t + d, 3), "line": li})
            t += d
    return words


def whisper_words(audio, model, language):
    try:
        from faster_whisper import WhisperModel
        m = WhisperModel(model, compute_type="int8")
        segs, _ = m.transcribe(str(audio), language=language, word_timestamps=True, vad_filter=True)
        out = []
        for li, s in enumerate(segs):
            for w in s.words:
                out.append({"word": w.word.strip(), "start": round(w.start, 3), "end": round(w.end, 3), "line": li})
        return "faster-whisper", out
    except ImportError:
        pass
    try:
        import whisper
        m = whisper.load_model(model)
        r = m.transcribe(str(audio), language=language, word_timestamps=True)
        out = []
        for li, s in enumerate(r["segments"]):
            for w in s.get("words", []):
                out.append({"word": w["word"].strip(), "start": round(w["start"], 3), "end": round(w["end"], 3), "line": li})
        return "openai-whisper", out
    except ImportError:
        return None, None


def retext(words, lines):
    """Keep model timing, take the words from the approved script (same count per position, best effort)."""
    script_toks = [(li, t) for li, l in enumerate(lines) for t in l.split()]
    if not words:
        return words
    if len(script_toks) == len(words):
        return [{**w, "word": t, "line": li} for w, (li, t) in zip(words, script_toks)]
    # different counts: stretch script tokens over the heard timeline
    a, b = words[0]["start"], words[-1]["end"]
    segs = [[w["start"], w["end"]] for w in words]
    return spread(lines, [[a, b]]) if len(segs) < 2 else spread(lines, merge_by_lines(words, len(lines)))


def merge_by_lines(words, n):
    """Group heard words into n spans split at the n-1 largest gaps."""
    gaps = sorted(range(1, len(words)), key=lambda i: words[i]["start"] - words[i - 1]["end"], reverse=True)[: n - 1]
    cuts = sorted(gaps)
    spans, prev = [], 0
    for c in cuts + [len(words)]:
        spans.append([words[prev]["start"], words[c - 1]["end"]])
        prev = c
    return spans


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("audio")
    ap.add_argument("out")
    ap.add_argument("--model", default="small")
    ap.add_argument("--language")
    ap.add_argument("--script")
    ap.add_argument("--force-script", action="store_true", help="skip Whisper even if installed")
    a = ap.parse_args()
    lines = read_script(a.script) if a.script else None
    backend, words = (None, None) if a.force_script else whisper_words(a.audio, a.model, a.language)
    if words is None:
        if not lines:
            die("no Whisper backend installed. Install faster-whisper, or pass --script script.txt for rough timing.")
        backend, words = "script-spread", spread(lines, speech_segments(a.audio))
    elif lines:
        words = retext(words, lines)
        backend += "+script-text"
    out_lines = {}
    for w in words:
        out_lines.setdefault(w["line"], []).append(w)
    doc = {"backend": backend, "audio": str(a.audio), "words": words,
           "lines": [{"text": " ".join(x["word"] for x in ws), "start": ws[0]["start"], "end": ws[-1]["end"]}
                     for _, ws in sorted(out_lines.items())]}
    Path(a.out).write_text(json.dumps(doc, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{a.out}: {len(words)} words, {len(doc['lines'])} lines via {backend}")


if __name__ == "__main__":
    main()
