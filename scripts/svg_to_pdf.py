#!/usr/bin/env python3
"""Convert the English SVG figures to PDF with headless Chromium, because XeLaTeX cannot read SVG.

Usage: python3 scripts/svg_to_pdf.py OUTPUT_DIR   (set CHROME_BIN to choose the browser)
"""
from pathlib import Path
import re
import subprocess
import sys

from export_slides import ROOT, find_chrome


def main():
    out, chrome = Path(sys.argv[1]).resolve(), find_chrome()
    if not chrome:
        sys.exit("No Chromium found; set CHROME_BIN.")
    out.mkdir(parents=True, exist_ok=True)
    for svg in sorted((ROOT / "assets/figures/en").glob("*.svg")):
        source = svg.read_text(encoding="utf-8")
        width, height = re.search(r'width="(\d+)" height="(\d+)"', source).groups()
        page = out / (svg.stem + ".html")
        page.write_text(f'<!doctype html><meta charset="utf-8"><style>@page{{size:{width}px {height}px;margin:0}}'
                        f'body{{margin:0}}svg{{display:block}}</style>{source}', encoding="utf-8")
        subprocess.run([chrome, "--headless", "--no-sandbox", "--disable-gpu", "--no-pdf-header-footer",
                        f"--print-to-pdf={out / (svg.stem + '.pdf')}", page.as_uri()],
                       check=True, timeout=60, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        page.unlink()


if __name__ == "__main__":
    main()
