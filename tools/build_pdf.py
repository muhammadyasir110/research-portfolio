"""Build Research_Portfolio_Summary.pdf from Research_Portfolio_Summary.md.

Usage: python tools/build_pdf.py   (needs: markdown, pypdf, and Google Chrome or Chromium on PATH)
The Markdown file is the editable source; edit it and re-run this script.
"""
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import markdown
from pypdf import PdfReader, PdfWriter

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "Research_Portfolio_Summary.md"
OUT = ROOT / "Research_Portfolio_Summary.pdf"

CSS = """
@page { size: A4; margin: 13mm 15mm 12mm 15mm; }
* { box-sizing: border-box; }
body { font-family: 'Inter', 'DejaVu Sans', sans-serif; font-size: 9.4pt; line-height: 1.4; color: #1d2433; margin: 0; }
h1 { font-size: 16pt; margin: 0 0 1.5mm; color: #0f1f3d; letter-spacing: -0.2px; }
h1 + p { margin: 0 0 2.5mm; color: #4a5468; font-size: 8.4pt; padding-bottom: 2mm; border-bottom: 1.4px solid #0f1f3d; }
h2 { font-size: 11pt; color: #0f1f3d; margin: 3.2mm 0 1.2mm; padding-bottom: 0.6mm; border-bottom: 0.6px solid #c9d1e0; }
p { margin: 0 0 1.5mm; }
ul, ol { margin: 0 0 1.6mm; padding-left: 4.6mm; }
li { margin: 0 0 0.6mm; }
a { color: #1f4fb8; text-decoration: none; white-space: nowrap; }
strong { color: #0f1f3d; }
table { width: 100%; border-collapse: collapse; margin: 1mm 0 1.8mm; font-size: 8.8pt; }
th { text-align: left; background: #e8eef9; color: #0f1f3d; font-weight: 600; padding: 1mm 1.6mm; border-bottom: 0.8px solid #9fb0cf; }
td { padding: 0.8mm 1.6mm; border-bottom: 0.5px solid #dde3ee; vertical-align: top; }
h2 { break-after: avoid; } table, li { break-inside: avoid; }
"""


def main() -> None:
    text = SRC.read_text(encoding="utf-8")
    meta = {}
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if m:
        for line in m.group(1).splitlines():
            k, _, v = line.partition(":")
            meta[k.strip()] = v.strip()
        text = text[m.end():]
    # line break between the two header lines
    text = re.sub(r"(CGPA 3\.28/4\.00)\n", r"\1  \n", text)
    body = markdown.markdown(text, extensions=["tables", "sane_lists"])
    html = f"<!DOCTYPE html><html lang='en'><head><meta charset='utf-8'><title>{meta.get('title', '')}</title><style>{CSS}</style></head><body>{body}</body></html>"
    chrome = next((c for c in ("google-chrome", "chromium", "chromium-browser") if shutil.which(c)), None)
    if not chrome:
        sys.exit("Chrome or Chromium is required")
    with tempfile.TemporaryDirectory() as td:
        h = Path(td) / "s.html"
        h.write_text(html, encoding="utf-8")
        raw = Path(td) / "raw.pdf"
        subprocess.run([chrome, "--headless=new", "--no-sandbox", "--disable-gpu", "--no-pdf-header-footer",
                        f"--print-to-pdf={raw}", h.as_uri()], check=True, capture_output=True)
        r = PdfReader(raw)
        w = PdfWriter()
        for p in r.pages:
            w.add_page(p)
        w.add_metadata({"/Title": meta.get("title", ""), "/Author": meta.get("author", ""),
                        "/Subject": "Research portfolio summary: MPhil thesis, two ML research projects, research direction",
                        "/Keywords": "probabilistic forecasting; inventory optimization; uncertainty quantification; explainable AI",
                        "/Creator": "tools/build_pdf.py from Research_Portfolio_Summary.md"})
        with open(OUT, "wb") as f:
            w.write(f)
    print(OUT, len(PdfReader(OUT).pages), "pages")


if __name__ == "__main__":
    main()
