#!/usr/bin/env python3
"""Check what this computer has for the studio, and whether a newer plugin version exists.

Usage:
  python3 doctor.py            # tool check
  python3 doctor.py --update   # also compare with the latest published version (one HTTPS GET, no data sent)
  python3 doctor.py --json     # machine-readable
"""
import json
import shutil
import subprocess
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MANIFEST = ROOT / ".claude-plugin" / "plugin.json"

TOOLS = [
    # name, required, what it does, how to install
    ("ffmpeg", True, "cuts, mixes, renders and measures audio and video",
     "macOS: brew install ffmpeg | Windows: winget install Gyan.FFmpeg | Linux: sudo apt install ffmpeg"),
    ("ffprobe", True, "reads media details (comes with ffmpeg)", "installed with ffmpeg"),
    ("python3", True, "runs the studio scripts", "https://www.python.org/downloads/"),
    ("node", False, "optional: Remotion animations and HTML-to-PNG carousels", "https://nodejs.org/"),
    ("whisper", False, "optional: word-timed transcripts (openai-whisper)", "pip install -U openai-whisper"),
    ("whisper-cli", False, "optional: fast local transcripts (whisper.cpp)", "macOS: brew install whisper-cpp"),
]


def py_module(name):
    try:
        __import__(name)
        return True
    except Exception:
        return False


def latest_version():
    data = json.loads(MANIFEST.read_text())
    repo = (data.get("repository") or "").rstrip("/").removesuffix(".git")
    if "github.com/" not in repo:
        return None, "no repository URL in plugin.json"
    owner_repo = repo.split("github.com/")[1]
    url = f"https://raw.githubusercontent.com/{owner_repo}/main/plugins/{data['name']}/.claude-plugin/plugin.json"
    try:
        with urllib.request.urlopen(url, timeout=8) as r:
            return json.loads(r.read().decode())["version"], None
    except Exception as e:  # offline or private: not an error for the user
        return None, f"could not reach {url} ({e.__class__.__name__})"


def vtuple(v):
    return tuple(int(x) for x in v.split(".") if x.isdigit())


def main():
    as_json = "--json" in sys.argv
    report = {"tools": {}, "python": {}, "plugin": {}}
    for name, required, why, how in TOOLS:
        report["tools"][name] = {"found": shutil.which(name) is not None, "required": required, "why": why, "install": how}
    for mod, why in [("faster_whisper", "optional: fast word timestamps"), ("whisper", "optional: word timestamps"),
                     ("PIL", "optional: carousel PDF and image checks"), ("playwright", "optional: HTML slides to PNG")]:
        report["python"][mod] = {"found": py_module(mod), "why": why}
    data = json.loads(MANIFEST.read_text())
    report["plugin"] = {"name": data["name"], "version": data.get("version")}
    if "--update" in sys.argv:
        latest, err = latest_version()
        report["plugin"]["latest"] = latest
        if err:
            report["plugin"]["updateNote"] = err
        elif latest and vtuple(latest) > vtuple(data.get("version", "0")):
            report["plugin"]["updateNote"] = (
                f"Version {latest} is out. In Claude Code run: claude plugin update {data['name']}@work-smarter-kits "
                "(or turn on auto-update: /plugin > Marketplaces > work-smarter-kits > Enable auto-update).")
        else:
            report["plugin"]["updateNote"] = "up to date"
    if as_json:
        print(json.dumps(report, indent=2))
        return 0
    missing_required = False
    print(f"creator-studio {report['plugin']['version']}")
    for name, info in report["tools"].items():
        mark = "ok " if info["found"] else ("MISSING" if info["required"] else "-- ")
        print(f"  [{mark}] {name:12} {info['why']}")
        if not info["found"]:
            print(f"            install: {info['install']}")
            missing_required |= info["required"]
    for mod, info in report["python"].items():
        print(f"  [{'ok ' if info['found'] else '-- '}] py:{mod:9} {info['why']}")
    if "updateNote" in report["plugin"]:
        print(f"  update: {report['plugin']['updateNote']}")
    if missing_required:
        print("Some required tools are missing. Install them, then run this again.")
        return 1
    print("Ready.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
