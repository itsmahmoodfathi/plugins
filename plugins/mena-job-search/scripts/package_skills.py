#!/usr/bin/env python3
"""Zip each skill folder for upload to Claude (Settings > Capabilities > Skills) or any tool that takes a skill zip.

Usage: python3 scripts/package_skills.py [--out dist]
Writes one <skill-name>.zip per folder in skills/. MIT licence.
"""
import argparse
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--out', default=str(ROOT / 'dist'))
    out = Path(ap.parse_args().out)
    out.mkdir(parents=True, exist_ok=True)
    for skill in sorted((ROOT / 'skills').iterdir()):
        if not (skill / 'SKILL.md').exists():
            continue
        target = out / f'{skill.name}.zip'
        with zipfile.ZipFile(target, 'w', zipfile.ZIP_DEFLATED) as z:
            for f in sorted(skill.rglob('*')):
                if f.is_file() and '__pycache__' not in f.parts:
                    z.write(f, Path(skill.name) / f.relative_to(skill))
        print(target)


if __name__ == '__main__':
    main()
