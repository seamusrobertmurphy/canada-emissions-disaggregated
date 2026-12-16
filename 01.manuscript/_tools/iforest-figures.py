#!/usr/bin/env python3
"""Collect the figure files iForest asks for, after a render of the dated manuscript.

The guide, saved as 04.references/iForest-guide-for-authors-20261205.txt, asks for
each figure "as a separate file", "300dpi or above, at least 18.0 cm in width", in
"EPS/PDF format (especially suitable for diagrams) or JPEG/TIFF format (preferred
format for photos or images)", with a file name such as fig1.jpg.

The render writes every figure to 03.outputs/PNG/. This script copies the three
figures of the main text and the supplementary figure into
01.manuscript/Figures-DATE/, the map as a TIFF and the two graphs as PDF, and stops
with an error if a file is missing, narrower than 18.0 cm or under 300 dpi. Run it
before the tracked files under 03.outputs/PNG/ are put back.

Run:  python3 01.manuscript/_tools/iforest-figures.py 01.manuscript/Manuscript-DATE.qmd
"""
import pathlib
import re
import shutil
import subprocess
import sys
from PIL import Image

src = pathlib.Path(sys.argv[1]).resolve()
# A dated copy such as Manuscript-20261207.qmd has the tag -20261207, and the master, which holds the latest draft since 14 December 2026, has none.
dated = re.search(r"-(\d{8})$", src.stem)
tag = f"-{dated.group(1)}" if dated else ""
png = src.parent.parent / "03.outputs" / "PNG"
out = src.parent / f"Figures{tag}"
out.mkdir(exist_ok=True)
Image.MAX_IMAGE_PIXELS = None

def raster(name, target, dpi=300):
    im = Image.open(png / name)
    cm = im.width / dpi * 2.54
    if cm < 18.0:
        raise SystemExit(f"{name} is {cm:.2f} cm wide at {dpi} dpi, under 18.0 cm")
    if target.suffix == ".tif":
        im.convert("RGB").save(target, compression="tiff_lzw", dpi=(dpi, dpi))
    else:
        shutil.copy(png / name, target)
    return f"{target.name}: {im.width} x {im.height} px, {cm:.2f} cm wide at {dpi} dpi, {target.stat().st_size / 1e6:.2f} Mb"

def vector(name, target):
    shutil.copy(png / name, target)
    size = re.search(r"Page size:\s+([\d.]+) x ([\d.]+) pts", subprocess.run(["pdfinfo", str(target)], capture_output=True, text=True).stdout)
    cm = float(size.group(1)) / 72 * 2.54
    if cm < 18.0:
        raise SystemExit(f"{name} is {cm:.2f} cm wide, under 18.0 cm")
    return f"{target.name}: vector PDF, {cm:.2f} cm wide, {target.stat().st_size / 1e6:.2f} Mb"

# The figures of the main text, numbered in the order their chunks print, as Quarto
# numbers them. A chunk with "output: false" prints nothing and is skipped. Until
# 9 December 2026 this was a fixed list, which wrote Fig. 3 into fig2.pdf, Fig. 2 into
# fig3.pdf and no file for Fig. 4.
chunks = re.findall(r"```\{r\}\n((?:#\|[^\n]*\n)+)", src.read_text(encoding="utf8"))
printed = [re.search(r"#\| label: (fig-[\w-]+)", c).group(1) for c in chunks
           if re.search(r"#\| label: fig-", c) and not re.search(r"#\| output: false", c)]
maps = {"fig-zones"}  # raster maps go to TIFF, graphs to vector PDF
lines = [raster(f"{f}-1.png", out / f"fig{i}.tif") if f in maps else vector(f"{f}-1.pdf", out / f"fig{i}.pdf")
         for i, f in enumerate(printed, 1)]
lines.append(raster("fig-cause-1.png", out / "figS1.png"))
for i, f in enumerate(printed, 1):
    print(f"  Fig. {i} = {f}")
for line in lines:
    print(" ", line)
