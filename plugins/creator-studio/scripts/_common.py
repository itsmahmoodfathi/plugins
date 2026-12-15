"""Shared helpers for creator-studio scripts. Standard library only; media work goes through ffmpeg."""
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

PLUGIN_ROOT = Path(__file__).resolve().parent.parent
TEMPLATES = PLUGIN_ROOT / "templates"


def die(msg, code=1):
    print(f"error: {msg}", file=sys.stderr)
    sys.exit(code)


def need(tool):
    if shutil.which(tool) is None:
        die(f"'{tool}' is not installed. Run scripts/doctor.py to see how to install it.")


def run(cmd, capture=True):
    """Run a command list. Returns CompletedProcess; raises a readable error on failure."""
    p = subprocess.run(cmd, capture_output=capture, text=True)
    if p.returncode != 0:
        tail = (p.stderr or "")[-1500:]
        die(f"command failed: {' '.join(map(str, cmd[:6]))} ...\n{tail}")
    return p


def find_project(start=None):
    """Walk up from start (or cwd) to the folder that holds studio/brand.json."""
    here = Path(start or os.getcwd()).resolve()
    for d in [here, *here.parents]:
        if (d / "studio" / "brand.json").is_file():
            return d
    return None


def load_brand(project=None, explicit=None):
    """Load the user's brand.json. Falls back to the neutral sample so scripts still run."""
    if explicit:
        return json.loads(Path(explicit).read_text(encoding="utf-8"))
    proj = find_project(project)
    if proj:
        return json.loads((proj / "studio" / "brand.json").read_text(encoding="utf-8"))
    print("note: no studio/brand.json found, using the neutral sample brand", file=sys.stderr)
    return json.loads((TEMPLATES / "project" / "studio" / "brand.json").read_text(encoding="utf-8"))


def probe(path):
    need("ffprobe")
    out = run(["ffprobe", "-v", "error", "-show_format", "-show_streams", "-of", "json", str(path)]).stdout
    return json.loads(out)


def duration(path):
    return float(probe(path)["format"]["duration"])


def has_video(path):
    return any(s.get("codec_type") == "video" and s.get("disposition", {}).get("attached_pic", 0) == 0
               for s in probe(path)["streams"])


def next_version_dir(base, prefix="v"):
    """posts/x/out/v001, v002 ... never overwrite an earlier render."""
    base = Path(base)
    base.mkdir(parents=True, exist_ok=True)
    n = 1
    while (base / f"{prefix}{n:03d}").exists():
        n += 1
    d = base / f"{prefix}{n:03d}"
    d.mkdir()
    return d


def hex_to_rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def ass_color(h, alpha=0):
    """#RRGGBB -> ASS &HAABBGGRR."""
    r, g, b = hex_to_rgb(h)
    return f"&H{alpha:02X}{b:02X}{g:02X}{r:02X}"
