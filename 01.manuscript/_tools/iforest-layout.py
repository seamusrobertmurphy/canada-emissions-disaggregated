#!/usr/bin/env python3
"""Lay a rendered manuscript out as iForest's guide for authors asks.

The guide, read on 5 December 2026 and saved as
04.references/iForest-guide-for-authors-20261205.txt, asks for one main text file
with the tables and their captions "at the end of the main text", each table "on a
single page preceded by a self-explaining caption", the figure legends "immediately
following the references", every figure "as a separate file", double line spacing,
and a main text file no larger than 2.5 Mb.

Quarto writes each table and figure where the text cites it, inside a one-cell
wrapper table that holds the caption. This script, run on the raw render:
  * moves every table wrapper, in order, to a Tables section after the references
  * replaces every figure by its legend under a Figure legends heading after the
    tables, and drops the picture and its file from the package
  * leaves a Supplementary material section, when the manuscript has one, last
  * sets the body text styles to double line spacing
  * drops the fonts the reference document embeds, about 4 Mb of Arial, Times New
    Roman and Consolas that every reader's machine already has
  * runs format-tables.py with --keep-captions, which sizes the tables and gives a
    wide one its own landscape page
  * starts each table, the figure legends and the supplementary list on a new page

With --in-place, asked by Seamus on 7 December 2026 to read the paper with its tables and
maps where the text cites them, the tables and figures stay where Quarto put them, and only
the spacing, fonts and table geometry are set. The file is then not laid out for upload.

Run:  python3 01.manuscript/_tools/iforest-layout.py [--in-place] <file.docx>
Stops with an error if it finds no float, or a float it cannot class.
"""
import copy
import re
import shutil
import subprocess
import sys
import pathlib
import zipfile
from lxml import etree

W = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
R = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
A = "http://schemas.openxmlformats.org/drawingml/2006/main"
PR = "http://schemas.openxmlformats.org/package/2006/relationships"
w = lambda tag: f"{{{W}}}{tag}"
text = lambda e: "".join(e.itertext()).strip()


def heading(model, words):
    """A copy of an existing unnumbered level 1 heading, with new words."""
    p = copy.deepcopy(model)
    runs = p.findall(w("r"))
    for r in runs[1:]:
        p.remove(r)
    for extra in p.findall(w("bookmarkStart")) + p.findall(w("bookmarkEnd")):
        p.remove(extra)
    runs[0].find(w("t")).text = words
    return p


def page_break():
    p = etree.Element(w("p"))
    etree.SubElement(etree.SubElement(p, w("r")), w("br")).set(w("type"), "page")
    return p


def write(path, parts):
    tmp = path.with_suffix(".tmp.docx")
    with zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as z:
        for n, data in parts.items():
            z.writestr(n, data)
    shutil.move(tmp, path)


def main(path, in_place=False):
    path = pathlib.Path(path)
    with zipfile.ZipFile(path) as z:
        parts = {n: z.read(n) for n in z.namelist()}
    doc = etree.fromstring(parts["word/document.xml"])
    body = doc.find(w("body"))

    tables, figures = [], []
    for el in list(body):
        if el.tag != w("tbl"):
            continue
        label = re.match(r"(Tab|Fig)\.[\s ]\d+", text(el))
        if not label:
            raise SystemExit(f"a table at the top level is neither Tab. nor Fig.: {text(el)[:60]!r}")
        (tables if label.group(1) == "Tab" else figures).append(el)
    if not tables and not figures:
        raise SystemExit("no table or figure found, so nothing was moved")

    heads = [p for p in body.findall(w("p")) if p.find(f"{w('pPr')}/{w('pStyle')}") is not None
             and p.find(f"{w('pPr')}/{w('pStyle')}").get(w("val")) == "Heading1"]
    refs = next(p for p in heads if text(p) == "References")
    supp = next((p for p in heads if text(p) == "Supplementary material"), None)
    if supp is not None:
        anchor = supp.getprevious() if supp.getprevious().tag == w("bookmarkStart") else supp
    else:
        anchor = body.find(w("sectPr"))

    dropped = set()
    block = []
    if in_place:
        tables_moved, figures_moved = [], []
    else:
        tables_moved, figures_moved = tables, figures
    if tables_moved:
        block.append(heading(refs, "Tables"))
        for t in tables:
            body.remove(t)
            block.append(t)
    if figures_moved:
        block.append(heading(refs, "Figure legends"))
        for f in figures:
            legends = [p for p in f.iter(w("p")) if re.match(r"Fig\.[\s ]\d+", text(p))]
            if len(legends) != 1:
                raise SystemExit(f"a figure has {len(legends)} legends: {text(f)[:60]!r}")
            for blip in f.iter(f"{{{A}}}blip"):
                dropped.add(blip.get(f"{{{R}}}embed"))
            body.remove(f)
            block.append(legends[0])
    for el in block:
        anchor.addprevious(el)
    parts["word/document.xml"] = etree.tostring(doc, xml_declaration=True, encoding="UTF-8", standalone=True)

    # drop the pictures the figures used, unless something else still uses them
    still = set(re.findall(rb'r:embed="([^"]+)"', parts["word/document.xml"]))
    rels = etree.fromstring(parts["word/_rels/document.xml.rels"])
    for rel in list(rels):
        if rel.get("Id") in dropped and rel.get("Id").encode() not in still:
            parts.pop("word/" + rel.get("Target"), None)
            rels.remove(rel)
    parts["word/_rels/document.xml.rels"] = etree.tostring(rels, xml_declaration=True, encoding="UTF-8", standalone=True)

    # double line spacing on the body text styles
    styles = etree.fromstring(parts["word/styles.xml"])
    spaced = 0
    for st in styles.findall(w("style")):
        if st.get(w("styleId")) in {"Normal", "BodyText", "FirstParagraph", "Abstract", "Bibliography"}:
            sp = st.find(f"{w('pPr')}/{w('spacing')}")
            if sp is not None and sp.get(w("line")):
                sp.set(w("line"), "480")
                sp.set(w("lineRule"), "auto")
                spaced += 1
    parts["word/styles.xml"] = etree.tostring(styles, xml_declaration=True, encoding="UTF-8", standalone=True)

    # embedded fonts
    fonts = [n for n in parts if n.startswith("word/fonts/")]
    for n in fonts + ["word/_rels/fontTable.xml.rels"]:
        parts.pop(n, None)
    table = etree.fromstring(parts["word/fontTable.xml"])
    for el in list(table.iter()):
        if isinstance(el.tag, str) and etree.QName(el).localname.startswith("embed"):
            el.getparent().remove(el)
    parts["word/fontTable.xml"] = etree.tostring(table, xml_declaration=True, encoding="UTF-8", standalone=True)
    settings = etree.fromstring(parts["word/settings.xml"])
    for tag in ("embedTrueTypeFonts", "saveSubsetFonts"):
        for el in settings.findall(w(tag)):
            settings.remove(el)
    parts["word/settings.xml"] = etree.tostring(settings, xml_declaration=True, encoding="UTF-8", standalone=True)
    write(path, parts)

    subprocess.run([sys.executable, str(pathlib.Path(__file__).with_name("format-tables.py")), "--keep-captions", str(path)], check=True)
    if in_place:
        print(f"  {path.name}: {len(tables)} tables and {len(figures)} figures left in place, {len(fonts)} embedded fonts "
              f"dropped, {spaced} styles set to double spacing, {path.stat().st_size / 1e6:.2f} Mb")
        return

    # a new page before each table, the figure legends and the supplementary list, unless a
    # section break, which format-tables.py writes around a landscape table, already gives one
    with zipfile.ZipFile(path) as z:
        parts = {n: z.read(n) for n in z.namelist()}
    doc = etree.fromstring(parts["word/document.xml"])
    body = doc.find(w("body"))
    is_head = lambda el, words: el.tag == w("p") and text(el) in words
    start = next(i for i, el in enumerate(body) if is_head(el, {"Tables", "Figure legends"}))
    breaks = 0
    for el in list(body)[start + 1:]:
        if not (el.tag == w("tbl") or is_head(el, {"Figure legends", "Supplementary material"})):
            continue
        prev = el.getprevious()
        while prev is not None and prev.tag in (w("bookmarkStart"), w("bookmarkEnd")):
            prev = prev.getprevious()
        if prev.find(f"{w('pPr')}/{w('sectPr')}") is not None or is_head(prev, {"Tables"}):
            continue
        (prev.getnext()).addprevious(page_break())
        breaks += 1
    parts["word/document.xml"] = etree.tostring(doc, xml_declaration=True, encoding="UTF-8", standalone=True)
    write(path, parts)
    print(f"  {path.name}: {len(tables)} tables moved after the references, {len(figures)} figures replaced by "
          f"legends, {len(dropped)} pictures and {len(fonts)} embedded fonts dropped, {spaced} styles set to "
          f"double spacing, {breaks} page breaks added, {path.stat().st_size / 1e6:.2f} Mb")


if __name__ == "__main__":
    flags = {"--in-place"}
    for f in [a for a in sys.argv[1:] if a not in flags]:
        main(f, in_place="--in-place" in sys.argv)
