#!/usr/bin/env python3
"""Package each skill as a self-contained zip for tools that take single skills
(claude.ai Skills upload, Codex and other Agent Skills readers, or a plain download).

Each zip holds <skill>/SKILL.md plus the plugin's scripts/, references/ and templates/, with
${CLAUDE_PLUGIN_ROOT} rewritten to the skill folder so paths still work outside a plugin.
Usage: python3 tools/package_skills.py [plugins/creator-studio] [--out dist]
"""
import argparse
import re
import shutil
import tempfile
import zipfile
from pathlib import Path


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("plugin", nargs="?", default="plugins/creator-studio")
    ap.add_argument("--out", default="dist")
    a = ap.parse_args()
    plugin = Path(a.plugin)
    out = Path(a.out)
    out.mkdir(exist_ok=True)
    shared = [d for d in ("scripts", "references", "templates") if (plugin / d).is_dir()]
    for skill in sorted((plugin / "skills").iterdir()):
        md = skill / "SKILL.md"
        if not md.is_file():
            continue
        tmp = Path(tempfile.mkdtemp()) / skill.name
        shutil.copytree(skill, tmp)
        for d in shared:
            shutil.copytree(plugin / d, tmp / d, ignore=shutil.ignore_patterns("__pycache__"))
        text = md.read_text(encoding="utf-8")
        text = text.replace("${CLAUDE_PLUGIN_ROOT}", "<this skill folder>")
        text = re.sub(r"\(if that text was not replaced by a path, the root is two folders above this file\)", "", text)
        (tmp / "SKILL.md").write_text(text, encoding="utf-8")
        z = out / f"{plugin.name}-{skill.name}.zip"
        with zipfile.ZipFile(z, "w", zipfile.ZIP_DEFLATED) as zf:
            for f in sorted(tmp.rglob("*")):
                if f.is_file():
                    zf.write(f, f.relative_to(tmp.parent))
        print(z)


if __name__ == "__main__":
    main()
