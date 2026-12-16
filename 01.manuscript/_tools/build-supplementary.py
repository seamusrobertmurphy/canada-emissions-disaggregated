#!/usr/bin/env python3
"""Write each supplementary item of a dated supplement source as its own file.

iForest's guide for authors asks that "each additional file is a single table,
figure or movie" and that no PDF runs past one sheet. This script splits
Online-Resources-DATE.qmd at its "**Tab. S1**" and "**Fig. S1**" items, renders
each item with its caption to a plain web page, and prints that page to PDF
with headless Chrome, which keeps every table cell on the lines flextable set.
A table whose PDF runs past one page is written as a one-sheet .xlsx instead,
from the CSV files the item reads, one after another, with its caption in the first row.

Run from the repository root:
  python3 01.manuscript/_tools/build-supplementary.py 01.manuscript/Online-Resources-DATE.qmd
Output goes to 01.manuscript/Supplementary-DATE/, with a manifest.tsv of name,
file, format, pages, title and description.
"""
import csv
import pathlib
import re
import shutil
import subprocess
import sys

import openpyxl

src = pathlib.Path(sys.argv[1]).resolve()
here = src.parent
# A dated copy such as Manuscript-20261207.qmd has the tag -20261207, and the master, which holds the latest draft since 14 December 2026, has none.
dated = re.search(r"-(\d{8})$", src.stem)
tag = f"-{dated.group(1)}" if dated else ""
out = here / f"Supplementary{tag}"
out.mkdir(exist_ok=True)
text = src.read_text(encoding="utf-8")

yaml_end = text.index("\n---", 4) + 4
body = text[yaml_end:]
keep = re.findall(r"(?m)^(?:bibliography|csl):.*$", text[:yaml_end])
yaml = "\n".join(["---", "format:", "  html:", "    minimal: true", "    embed-resources: true", *keep,
                  "execute:", "  echo: false", "  warning: false", "  message: false", "---", ""])
first = re.search(r"(?m)^\*\*(Tab|Fig)\. S\d+\*\*", body).start()
setup = body[: body.index("```", body.index("```") + 3) + 3]
items_text, refs = body[first:].split("\n**References**", 1)
items = [p for p in re.split(r"(?m)^(?=\*\*(?:Tab|Fig)\. S\d+\*\*)", items_text) if p.strip()]

rows = []
for item in items:
    name, caption = re.match(r"\*\*((?:Tab|Fig)\. S\d+)\*\* (.*)", item).groups()
    title, _, description = caption.partition(". ")
    stem = name.replace(". ", "_")
    tmp = here / f"{stem}.qmd"
    tail = "\n**References**" + refs if "[@" in item else ""
    tmp.write_text(yaml + setup + "\n\n" + item.rstrip() + "\n" + tail, encoding="utf-8")
    subprocess.run(["quarto", "render", tmp.name, "--to", "html"], cwd=here, check=True, capture_output=True)
    page = here / f"{stem}.html"
    pdf = out / f"{stem}.pdf"
    subprocess.run(["google-chrome", "--headless", "--no-pdf-header-footer", f"--print-to-pdf={pdf}", page.as_uri()],
                   check=True, capture_output=True)
    pages = int(re.search(r"Pages:\s+(\d+)", subprocess.run(["pdfinfo", str(pdf)], capture_output=True, text=True).stdout).group(1))
    file, fmt = pdf.name, "PDF"
    table = re.search(r'read_tbl\("([^"]+)"\)', item)
    if pages > 1 and table:
        pdf.unlink()
        wb = openpyxl.Workbook()
        ws = wb.active
        ws.title = stem
        ws.append([f"{name} {caption}"])
        ws.append([])
        for k, csv_name in enumerate(re.findall(r'read_tbl\("([^"]+)"\)', item)):
            if k:
                ws.append([])
            with open(here.parent / "03.outputs" / "TBL" / csv_name, newline="", encoding="utf-8") as f:
                for r in csv.reader(f):
                    ws.append(r)
        file, fmt = f"{stem}.xlsx", "XLSX"
        wb.save(out / file)
    for f in (tmp, page):
        f.unlink()
    shutil.rmtree(here / f"{stem}_files", ignore_errors=True)
    rows.append([name, file, fmt, str(pages), title + ".", description.strip()])
    print(name, file, fmt, pages, "page(s)")

with open(out / "manifest.tsv", "w", newline="", encoding="utf-8") as f:
    csv.writer(f, delimiter="\t").writerows([["name", "file", "format", "pages", "title", "description"]] + rows)
