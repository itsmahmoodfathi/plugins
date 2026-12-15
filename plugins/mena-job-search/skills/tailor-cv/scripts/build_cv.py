#!/usr/bin/env python3
"""Build an ATS-safe CV (.docx, and .pdf when LibreOffice is installed) from a CV written in Markdown.

Input format (the same as profile/master-cv.md):
  ## Contact            lines "- Name: ...", "- Email: ...", "- Phone: ...", "- City, Country: ...", "- LinkedIn: ..."
  ## Summary            plain paragraph
  ## Experience         "### Title | Company | City | Mon YYYY - Present" then "- bullet" lines
  ## Any other section  "###" sub-items, bullets and paragraphs
Arabic CVs: write the same structure with Arabic text; the document switches to right-to-left when most text is Arabic.
A "### ..." item that contains "(hidden)" is skipped. HTML comments are ignored.

Usage: python3 build_cv.py cv.md --out "Firstname Lastname CV" [--font Arial] [--size 10.5] [--no-pdf]
Needs: python-docx (pip install python-docx). PDF: LibreOffice (soffice) on PATH.
Free software, MIT licence.
"""
import argparse
import re
import shutil
import subprocess
import sys
from pathlib import Path

try:
    from docx import Document
    from docx.oxml import OxmlElement
    from docx.oxml.ns import qn
    from docx.shared import Cm, Pt
except ImportError:
    sys.exit('python-docx is missing. Install it with: pip install python-docx')

ARABIC = re.compile(r'[؀-ۿݐ-ݿﭐ-﷿ﹰ-﻿]')
CONTACT_HEADINGS = {'contact', 'contact details', 'بيانات التواصل', 'التواصل', 'معلومات الاتصال'}
LRE, PDF = chr(0x202A), chr(0x202C)
EMPTY_VALUE = re.compile(r'^\s*-?\s*[^:]{0,40}:\s*$')


def is_arabic_text(text):
    letters = re.findall(r'[A-Za-z؀-ۿ]', text)
    return bool(letters) and sum(1 for c in letters if ARABIC.match(c)) / len(letters) > 0.5


def set_rtl(paragraph, rtl):
    if not rtl:
        return
    ppr = paragraph._p.get_or_add_pPr()
    bidi = OxmlElement('w:bidi')
    ppr.append(bidi)  # a right-to-left paragraph starts on the right by default


def add_run(paragraph, text, font, size, bold=False, rtl=False):
    run = paragraph.add_run(text)
    run.bold = bold
    run.font.name = font
    run.font.size = Pt(size)
    rpr = run._r.get_or_add_rPr()
    fonts = rpr.find(qn('w:rFonts'))
    if fonts is None:
        fonts = OxmlElement('w:rFonts')
        rpr.append(fonts)
    for attr in ('w:ascii', 'w:hAnsi', 'w:cs', 'w:eastAsia'):
        fonts.set(qn(attr), font)
    if bold:
        rpr.append(OxmlElement('w:bCs'))
    if rtl and ARABIC.search(text):
        rpr.append(OxmlElement('w:rtl'))
        szcs = OxmlElement('w:szCs')
        szcs.set(qn('w:val'), str(int(size * 2)))
        rpr.append(szcs)
    return run


def add_inline(paragraph, text, font, size, rtl, bold=False):
    """Supports **bold** inside a line."""
    parts = re.split(r'(\*\*[^*]+\*\*)', text)
    for part in parts:
        if not part:
            continue
        if part.startswith('**') and part.endswith('**'):
            add_run(paragraph, part[2:-2], font, size, True, rtl)
        else:
            add_run(paragraph, part, font, size, bold, rtl)


def spacing(paragraph, before=0, after=2):
    paragraph.paragraph_format.space_before = Pt(before)
    paragraph.paragraph_format.space_after = Pt(after)


def parse(md):
    md = re.sub(r'<!--.*?-->', '', md, flags=re.S)
    sections, current = [], None
    for raw in md.splitlines():
        line = raw.rstrip()
        if line.startswith('# ') and not line.startswith('## '):
            continue  # document title, not printed
        if line.startswith('## '):
            current = {'title': line[3:].strip(), 'items': []}
            sections.append(current)
        elif current is not None and line.strip():
            current['items'].append(line)
    return sections


def contact_block(items):
    fields = {}
    for line in items:
        m = re.match(r'^\s*-\s*([^:]+):\s*(.+)$', line)
        if m and m.group(2).strip():
            fields[m.group(1).strip().lower()] = m.group(2).strip()
    name = fields.pop('name', '') or fields.pop('الاسم', '')
    order = ['city, country', 'المدينة', 'phone', 'الهاتف', 'email', 'البريد', 'linkedin', 'portfolio or github (optional)', 'portfolio', 'github']
    rest = [fields.pop(k) for k in order if k in fields]
    rest += list(fields.values())
    return name, rest


def build(md_path, out_base, font, size, make_pdf):
    text = Path(md_path).read_text(encoding='utf-8')
    rtl = is_arabic_text(text)
    sections = parse(text)
    doc = Document()
    sec = doc.sections[0]
    sec.top_margin = sec.bottom_margin = Cm(1.8)
    sec.left_margin = sec.right_margin = Cm(2.0)
    if rtl:
        sec._sectPr.append(OxmlElement('w:bidi'))
    normal = doc.styles['Normal']
    normal.font.name = font
    normal.font.size = Pt(size)

    for section in sections:
        title = section['title']
        items = [i for i in section['items'] if not EMPTY_VALUE.match(i) and i.strip() not in ('-', '- ')]
        if title.lower() in CONTACT_HEADINGS:
            name, rest = contact_block(section['items'])
            if name:
                p = doc.add_paragraph()
                set_rtl(p, rtl)
                add_run(p, name, font, size + 8, True, rtl)
                spacing(p, 0, 2)
            if rest:
                p = doc.add_paragraph()
                set_rtl(p, rtl)
                if rtl:  # keep phone numbers, emails and links left-to-right inside an Arabic line
                    rest = [f if ARABIC.search(f) else LRE + f + PDF for f in rest]
                add_run(p, ' | '.join(rest), font, size, False, rtl)
                spacing(p, 0, 6)
            continue
        if not items:
            continue
        h = doc.add_paragraph()
        set_rtl(h, rtl)
        add_run(h, title.upper() if not rtl else title, font, size + 1.5, True, rtl)
        spacing(h, 8, 3)
        bottom = OxmlElement('w:pBdr')
        line = OxmlElement('w:bottom')
        for k, v in (('w:val', 'single'), ('w:sz', '6'), ('w:space', '1'), ('w:color', '808080')):
            line.set(qn(k), v)
        bottom.append(line)
        h._p.get_or_add_pPr().append(bottom)

        skip = False
        for item in items:
            if item.startswith('### '):
                head = item[4:].strip()
                skip = '(hidden)' in head.lower()
                if skip:
                    continue
                parts = [x.strip() for x in head.split('|') if x.strip()]
                p = doc.add_paragraph()
                set_rtl(p, rtl)
                spacing(p, 5, 1)
                if parts:
                    add_run(p, parts[0], font, size, True, rtl)
                if len(parts) > 1:
                    add_run(p, ('، ' if rtl else ', ') + ' | '.join(parts[1:]), font, size, False, rtl)
            elif skip:
                continue
            elif re.match(r'^\s*[-*]\s+', item):
                body = re.sub(r'^\s*[-*]\s+', '', item)
                p = doc.add_paragraph()
                set_rtl(p, rtl)
                spacing(p, 0, 1)
                fmt = p.paragraph_format
                if rtl:
                    fmt.right_indent, fmt.first_line_indent = Cm(0.5), Cm(-0.4)
                else:
                    fmt.left_indent, fmt.first_line_indent = Cm(0.5), Cm(-0.4)
                add_run(p, '- ', font, size, False, rtl)
                m = re.match(r'^([^:]{2,30}):\s+(.+)$', body)
                if m and section['title'].lower() in ('skills', 'المهارات'):
                    add_run(p, m.group(1) + ': ', font, size, True, rtl)
                    add_inline(p, m.group(2), font, size, rtl)
                else:
                    add_inline(p, body, font, size, rtl)
            else:
                p = doc.add_paragraph()
                set_rtl(p, rtl)
                spacing(p, 0, 2)
                add_inline(p, item.strip(), font, size, rtl)

    out_base = Path(out_base)
    out_base.parent.mkdir(parents=True, exist_ok=True)
    docx_path = out_base.with_suffix('.docx')
    doc.save(docx_path)
    print(f'docx: {docx_path}')
    if make_pdf:
        soffice = shutil.which('soffice') or shutil.which('libreoffice')
        if not soffice:
            print('pdf: skipped, LibreOffice not found. Open the .docx in Word or Google Docs and export as PDF.')
            return
        subprocess.run([soffice, '--headless', '--convert-to', 'pdf', '--outdir', str(docx_path.parent), str(docx_path)],
                       check=True, capture_output=True)
        print(f'pdf: {docx_path.with_suffix(".pdf")}')


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('markdown')
    ap.add_argument('--out', required=True, help='output path without extension, e.g. "applications/2026-12 Acme - Analyst/Nour Hassan CV"')
    ap.add_argument('--font', default='Arial', help='an ATS-safe system font: Arial, Calibri, Cambria, Times New Roman')
    ap.add_argument('--size', type=float, default=10.5)
    ap.add_argument('--no-pdf', action='store_true')
    a = ap.parse_args()
    build(a.markdown, a.out, a.font, a.size, not a.no_pdf)


if __name__ == '__main__':
    main()
