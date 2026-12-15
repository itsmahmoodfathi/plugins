#!/usr/bin/env python3
"""Build a carousel from slides.json: HTML per slide -> PNG per slide -> one image-only PDF.

Usage: python3 carousel.py slides.json OUTDIR [--brand studio/brand.json]
Needs a headless browser to turn HTML into PNG: Python playwright (pip install playwright &&
playwright install chromium) or Node playwright (npm i -g playwright). Without one it stops after
writing the HTML files, which you can open and screenshot yourself.
The PDF is built from the PNGs (pip install pillow), so no font file is ever embedded in it.
"""
import argparse
import html
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _common import TEMPLATES, die, load_brand, next_version_dir  # noqa: E402


def slide_html(s, brand):
    e = html.escape
    k = s.get("kind", "body")
    if k == "cover":
        inner = (f"<div class='kicker'>{e(s.get('kicker',''))}</div><h1>{e(s['title'])}</h1>"
                 f"<div class='note'>{e(s.get('note',''))}</div>")
    elif k == "list":
        inner = f"<h2>{e(s['title'])}</h2><ul>" + "".join(f"<li>{e(i)}</li>" for i in s.get("items", [])) + "</ul>"
    elif k == "quote":
        inner = f"<h2>{e(s['title'])}</h2><p>{e(s.get('body',''))}</p>"
    elif k == "cta":
        inner = f"<h2>{e(s['title'])}</h2><div class='handle'>{e(brand.get('handle',''))}</div>"
    else:
        inner = f"<h2>{e(s['title'])}</h2><p>{e(s.get('body',''))}</p>"
    return f"<div class='slide {k}'>{inner}</div>"


def fill(tpl, brand, content, progress):
    c, f, car = brand["colors"], brand.get("fonts", {}), brand.get("carousel", {})
    vals = {**c, "heading": f.get("heading", "Sans"), "body": f.get("body", "Sans"),
            "width": car.get("width", 1080), "height": car.get("height", 1350),
            "lang": brand.get("language", "en"), "dir": brand.get("direction", "ltr"),
            "content": content, "progress": progress}
    for key, val in vals.items():
        tpl = tpl.replace("{{" + key + "}}", str(val))
    return tpl


def shoot(pages, W, H):
    try:
        from playwright.sync_api import sync_playwright
        with sync_playwright() as p:
            b = p.chromium.launch()
            pg = b.new_page(viewport={"width": W, "height": H})
            for src, dst in pages:
                pg.goto(Path(src).resolve().as_uri())
                pg.wait_for_timeout(150)
                pg.screenshot(path=str(dst))
            b.close()
        return True
    except ImportError:
        pass
    if shutil.which("node"):
        js = ("const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();"
              f"const p=await b.newPage({{viewport:{{width:{W},height:{H}}}}});"
              f"for(const [s,d] of {json.dumps([[Path(s).resolve().as_uri(), str(d)] for s, d in pages])})"
              "{await p.goto(s);await p.waitForTimeout(150);await p.screenshot({path:d});}await b.close();})()"
              ".catch(e=>{console.error(e.message);process.exit(1)});")
        f = Path(tempfile.mkdtemp()) / "shoot.js"
        f.write_text(js)
        r = subprocess.run(["node", str(f)], capture_output=True, text=True)
        if r.returncode == 0:
            return True
        print(f"node playwright failed: {r.stderr[-300:]}", file=sys.stderr)
    return False


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("slides")
    ap.add_argument("outdir")
    ap.add_argument("--brand")
    a = ap.parse_args()
    brand = load_brand(explicit=a.brand)
    slides = json.loads(Path(a.slides).read_text(encoding="utf-8"))["slides"]
    tpl = (TEMPLATES / "carousel" / "slide.html").read_text(encoding="utf-8")
    out = next_version_dir(a.outdir, "carousel-v")
    car = brand.get("carousel", {})
    W, H = car.get("width", 1080), car.get("height", 1350)
    pages = []
    for i, s in enumerate(slides, 1):
        body = slide_html(s, brand)
        bar = f"<div class='bar'><i></i></div><div class='foot'>{i}/{len(slides)}</div>" if s.get("kind") != "cover" else ""
        page = fill(tpl, brand, body + bar, int(100 * i / len(slides)))
        hp = out / f"slide-{i:02d}.html"
        hp.write_text(page, encoding="utf-8")
        pages.append((hp, out / f"slide-{i:02d}.png"))
    if not shoot(pages, W, H):
        print(f"HTML written to {out}. Install playwright to export PNGs (see the top of this script).")
        return 2
    try:
        from PIL import Image
        imgs = [Image.open(d).convert("RGB") for _, d in pages]
        imgs[0].save(out / "carousel.pdf", save_all=True, append_images=imgs[1:])
    except ImportError:
        print("pillow not installed: PNGs only (pip install pillow for the PDF)")
    print(f"{out}: {len(pages)} slides")
    return 0


if __name__ == "__main__":
    sys.exit(main())
