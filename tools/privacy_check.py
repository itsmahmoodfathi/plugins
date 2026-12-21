#!/usr/bin/env python3
"""Block personal data from a public repo before every commit and in CI.

Checks every tracked text file for:
  - terms listed in a LOCAL, untracked deny file (default .privacy-denylist, one term per line):
    put real names, handles, emails, brand colours, font names, phone numbers there. It is git-ignored,
    so the list itself never becomes public.
  - generic leaks: email addresses, phone-like numbers, private keys, API-key shapes, absolute home paths.
  - fonts, audio, video and archives, and images outside assets/ (only drawn or screen images of the sample data
    belong there, never a photo of a person).
Usage: python3 tools/privacy_check.py [--deny FILE]   (exit 1 on any hit)
"""
import argparse
import re
import subprocess
import sys
from pathlib import Path

GENERIC = {
    "email address": re.compile(r"\b[\w.+-]+@[\w-]+\.[\w.]{2,}\b"),
    "home path": re.compile(r"/(Users|home)/(?!user\b|linuxbrew\b)[A-Za-z][\w.-]+/"),
    "private key": re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
    "api key shape": re.compile(r"\b(sk-[A-Za-z0-9]{20,}|AIza[0-9A-Za-z_-]{30,}|ghp_[A-Za-z0-9]{30,})\b"),
    "phone number": re.compile(r"(?<!\d)\+?\d{1,3}[ -]?\(?\d{2,4}\)?[ -]?\d{3,4}[ -]?\d{4}(?!\d)"),
}
ALLOW_EMAIL = re.compile(r"(noreply@|@example\.com|@anthropic\.com|^git@github\.com$)")
BLOCK_EXT = re.compile(r"\.(otf|ttf|woff2?|mp4|mov|m4a|wav|mp3|png|jpe?g|gif|webp|heic|pdf|zip)$", re.I)
ALLOW_IMAGE = re.compile(r"^assets/[\w-]+\.(png|gif)$")


def tracked():
    out = subprocess.run(["git", "ls-files", "-co", "--exclude-standard", "."], capture_output=True, text=True, encoding="utf-8").stdout
    return [Path(f) for f in out.splitlines() if f]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--deny", default=".privacy-denylist")
    a = ap.parse_args()
    deny = []
    if Path(a.deny).is_file():
        deny = [t.strip() for t in Path(a.deny).read_text(encoding="utf-8").splitlines() if t.strip() and not t.startswith("# ")]
    hits = []
    for f in tracked():
        if f.name == Path(a.deny).name or not f.is_file():
            continue
        if ALLOW_IMAGE.match(f.as_posix()):
            continue
        if BLOCK_EXT.search(f.name):
            hits.append(f"{f}: binary media, font or archive")
            continue
        try:
            text = f.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            hits.append(f"{f}: not a text file")
            continue
        low = text.lower()
        for term in deny:
            if term.lower() in low:
                hits.append(f"{f}: contains a denied term ({term[:2]}...)")
        for name, rx in GENERIC.items():
            for m in rx.finditer(text):
                if name == "email address" and ALLOW_EMAIL.search(m.group(0)):
                    continue
                if name == "phone number" and re.sub(r"\D", "", m.group(0)).count("0") >= 7:
                    continue  # placeholder numbers such as +20 100 000 0000
                hits.append(f"{f}: {name}: {m.group(0)[:40]}")
    if hits:
        print("privacy check FAILED:\n  " + "\n  ".join(hits[:60]), file=sys.stderr)
        return 1
    print(f"privacy check passed ({len(deny)} local terms, {len(GENERIC)} generic patterns)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
