#!/usr/bin/env python3
"""Posting pack: one paste file per platform plus an upload checklist. It never publishes anything.

Usage:
  python3 pack.py POST_DIR [--media out/v003/final.mp4]   # build POST_DIR/pack-vNNN/
  python3 pack.py POST_DIR --published "2026-12-20 20:00" [--links youtube=https://...]
        # after YOU confirm the post is live: append a row to studio/post-log.csv
Reads POST_DIR/copy.json and references/platforms.json (limits).
"""
import argparse
import csv
import hashlib
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _common import PLUGIN_ROOT, die, find_project, load_brand, next_version_dir  # noqa: E402


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def build(post, media):
    copy = json.loads((post / "copy.json").read_text(encoding="utf-8"))
    limits = json.loads((PLUGIN_ROOT / "references" / "platforms.json").read_text())
    brand = load_brand(project=post)
    out = next_version_dir(post, "pack-v")
    problems, rows = [], []
    tags = " ".join(t if t.startswith("#") else f"#{t}" for t in copy.get("hashtags", []))
    for plat in brand.get("platforms", []):
        lim = limits.get(plat, {})
        pp = copy.get("perPlatform", {}).get(plat, {})
        text = (pp.get("text") or copy.get("shared", "")).strip()
        cta = copy.get("cta", "").strip()
        n_tags = lim.get("hashtags", 5)
        use_tags = " ".join(tags.split()[:n_tags])
        body = "\n\n".join(x for x in [text, cta, use_tags] if x)
        title = (pp.get("title") or copy.get("title", "")).strip()
        lines = []
        if plat == "youtube":
            lines += [f"Title: {title}", "", "Description:", body]
            if title and len(title) > lim.get("title", 100):
                problems.append(f"youtube title {len(title)} > {lim['title']} characters")
        else:
            lines.append(body)
        if len(body) > lim.get("text", 10 ** 6):
            problems.append(f"{plat}: {len(body)} > {lim['text']} characters (shorten, or point to the full video)")
        if not text:
            problems.append(f"{plat}: no text")
        (out / f"{plat}.txt").write_text("\n".join(lines).strip() + "\n", encoding="utf-8")
        rows.append((plat, lim.get("label", plat), len(body)))
    ck = [f"# Upload checklist ({post.name})", "",
          f"Planned time: {copy.get('publishAt') or 'not set'} ({brand.get('timezone','local time')})", ""]
    if media:
        ck += [f"File: {media}", f"SHA-256: {sha(media)}", ""]
    for i, (plat, label, n) in enumerate(rows, 1):
        ck.append(f"{i}. {label}: upload the same file natively, paste {plat}.txt ({n} characters)"
                  + (", tick the platform's AI-content label" if copy.get("aiDisclosure") else "")
                  + ", set the time, schedule.")
    ck += ["", "Nothing here is published automatically. After it is live, run:",
           f"python3 pack.py {post} --published \"YYYY-MM-DD HH:MM\""]
    if problems:
        ck += ["", "## Fix before upload"] + [f"- {p}" for p in problems]
    (out / "CHECKLIST.md").write_text("\n".join(ck) + "\n", encoding="utf-8")
    print(out)
    for p in problems:
        print(f"WARN {p}")


def published(post, when, links):
    proj = find_project(post) or post.parent.parent
    log = proj / "studio" / "post-log.csv"
    new = not log.exists()
    meta = json.loads((post / "post.json").read_text(encoding="utf-8")) if (post / "post.json").exists() else {}
    with open(log, "a", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        if new:
            w.writerow(["published_at", "post", "title", "lane", "judged_on", "links"])
        w.writerow([when, post.name, meta.get("title", ""), meta.get("lane", ""), meta.get("judgedOn", ""), " ".join(links)])
    print(f"logged in {log}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("post")
    ap.add_argument("--media")
    ap.add_argument("--published")
    ap.add_argument("--links", nargs="*", default=[])
    a = ap.parse_args()
    post = Path(a.post).resolve()
    if not post.is_dir():
        die(f"{post} is not a folder")
    if a.published:
        published(post, a.published, a.links)
    else:
        if not (post / "copy.json").exists():
            die("copy.json missing: write the post text first (posting skill)")
        build(post, a.media)


if __name__ == "__main__":
    main()
