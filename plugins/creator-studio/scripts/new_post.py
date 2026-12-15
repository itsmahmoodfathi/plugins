#!/usr/bin/env python3
"""Create a new post folder from the template.

Usage: python3 new_post.py "Post title" [--slug my-slug] [--project DIR]
Creates posts/NNN-slug/ with script.txt, plan.md, facts.md, post.json. Never overwrites.
"""
import argparse
import re
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _common import TEMPLATES, die, find_project  # noqa: E402


def slugify(s):
    s = re.sub(r"[^\w\s-]", "", s.lower(), flags=re.UNICODE)
    s = re.sub(r"[\s_]+", "-", s).strip("-")
    return s[:48] or "post"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("title")
    ap.add_argument("--slug")
    ap.add_argument("--project")
    a = ap.parse_args()
    proj = find_project(a.project) or Path(a.project or ".").resolve()
    posts = proj / "posts"
    posts.mkdir(exist_ok=True)
    nums = [int(m.group(1)) for p in posts.iterdir() if (m := re.match(r"(\d{3,})-", p.name))]
    n = (max(nums) + 1) if nums else 1
    slug = a.slug or slugify(a.title)
    folder = posts / f"{n:03d}-{slug}"
    if folder.exists():
        die(f"{folder} already exists")
    shutil.copytree(TEMPLATES / "post", folder)
    for f in folder.iterdir():
        if f.is_file():
            t = f.read_text(encoding="utf-8")
            t = t.replace("{{title}}", a.title).replace("{{slug}}", slug).replace("{{id}}", f"{n:03d}")
            f.write_text(t, encoding="utf-8")
    (folder / "media").mkdir()
    (folder / "out").mkdir()
    print(folder)


if __name__ == "__main__":
    main()
