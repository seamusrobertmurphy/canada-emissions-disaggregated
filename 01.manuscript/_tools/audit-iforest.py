"""Audit of the iForest submission set, run after iforest-layout.py on every render.

Usage, from the repository root:
    python3 01.manuscript/_tools/audit-iforest.py 01.manuscript/Manuscript-YYYYMMDD.docx
    python3 01.manuscript/_tools/audit-iforest.py 01.manuscript/Manuscript-YYYYMMDD.docx --selftest SCRATCH_DIR

The limits are those of iForest's guide for authors, read on 5 December 2026 and saved as
04.references/iForest-guide-for-authors-20261205.txt. The script exits with status 1 if any
of nine checks fails.
  1. A word from the list in the repository's hidden, untracked settings folder appears in the set.
  2. The abstract is over 350 words, cites a reference, or prints a number absent from the Methods, Results and tables.
  3. A glossary count is used two ways, treatments other than four or accounts other than three.
  4. The reference list is over 50 works, or its length differs from the number of works cited.
  5. A table or figure is first cited out of order, cited and absent, or present and never cited.
  6. A supplementary item is first cited out of order, cited and not listed, listed and never cited,
     or listed without its file.
  7. A borrowed table, figure or box number sits outside its citation bracket.
  8. The Word file is not laid out as the guide asks: tables, figure legends and the supplementary
     list after the references, no picture inside, and no more than 2.5 Mb.
  9. A sentence runs past 30 words outside citation brackets, quotations and test statistics in
     parentheses, or the prose holds
     an em-dash, a plus or minus sign outside an interval in square brackets, or "per cent" after a numeral.
With --selftest each fault is planted in a fresh copy under SCRATCH_DIR, and its check must then
fail and name the planted fault, so a check that cannot fail is caught. The set itself is never written.
"""
import argparse
import re
import shutil
import subprocess
import sys
import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import audit as base  # noqa: E402  the helpers of the Climatic Change audit

ABSTRACT_MAX, REFERENCES_MAX, SIZE_MAX, SENTENCE_MAX = 350, 50, 2.5e6, 30
PROSE = ["Abstract", "Introduction", "Materials and Methods", "Results", "Discussion", "Conclusions"]
END = ["References", "Tables", "Figure legends", "Supplementary material"]
MENTION = re.compile(r"\b(Tab|Fig)\.[\s ](S?)(\d+)")
CITATION = re.compile(r"\([^()]*\b(?:19|20)\d{2}[a-z]?\b[^()]*\)")
# In an abstract a citation is a name before a year. A parenthesis of study years alone gives the design.
ABSTRACT_CITATION = re.compile(r"\([^()]*\b[A-Z][\w’'.\-]*(?: et al\.)? (?:19|20)\d{2}[a-z]?\b[^()]*\)")
UNPRINTED_YEAR = re.compile(r"abstract number ((?:19|20)\d{2}) is not printed")
# a test or an estimate in parentheses, such as (F(4, 7996) = 215.266, p < 0.001), is not counted as words
STATISTIC = re.compile(r"\((?:[^()]|\([^()]*\))*[=<](?:[^()]|\([^()]*\))*\)")
ABBREVIATION = re.compile(r"\b(et al|Fig|Tab|pp|p|vs|e\.g|i\.e|No|Vol|Ch|Eq)\.(?=[\s\u00a0])")
# an interval written as its bounds in square brackets, 421 [388 ± 461], the form set on 9 December 2026
INTERVAL = re.compile(r"\[[^\[\]±]*±[^\[\]±]*\]")


def text_of(sec, names):
    return " ".join(t for n in names for _, t in sec.get(n, []))


def check_abstract(sec):
    abstract = text_of(sec, ["Abstract"])
    bad = []
    n = len(abstract.split())
    if n > ABSTRACT_MAX:
        bad.append(f"abstract has {n} words, over {ABSTRACT_MAX}")
    if ABSTRACT_CITATION.search(abstract):
        bad.append(f"abstract cites a reference: {ABSTRACT_CITATION.search(abstract).group(0)}")
    # a design number, such as a sample size, is printed in the Methods
    merged = dict(sec, Results=sec.get("Materials and Methods", []) + sec.get("Results", []) + sec.get("Tables", []))
    more, note = base.check_abstract(merged)
    # the year of a guideline named in the abstract is printed in the Introduction
    intro = text_of(sec, ["Introduction"])
    printed = lambda y: re.search(r"(?<![\d.,])" + y + r"(?!\d|[.,]\d)", intro)
    more = [b for b in more if not (UNPRINTED_YEAR.match(b) and printed(UNPRINTED_YEAR.match(b).group(1)))]
    return bad + more, f"{n} words, {note}"


def check_references(sec, source):
    cited = base.keys_in(base.strip_source(source.read_text(encoding="utf8")))
    listed = [t for st, t in sec.get("References", []) if st == "Bibliography" and t.strip()]
    bad = []
    if len(listed) > REFERENCES_MAX:
        bad.append(f"{len(listed)} references, over {REFERENCES_MAX}")
    if len(listed) != len(cited):
        bad.append(f"{len(cited)} works cited in {source.name} and {len(listed)} in the reference list")
    return bad, f"{len(cited)} works cited, {len(listed)} listed"


def first_cited(sec, supplementary):
    first = {"Tab": [], "Fig": []}
    for name in PROSE:
        for st, t in sec.get(name, []):
            for m in MENTION.finditer(t):
                if bool(m.group(2)) == supplementary and not base.in_citation(t, m.start()):
                    n = int(m.group(3))
                    if n not in first[m.group(1)]:
                        first[m.group(1)].append(n)
    return first


def check_items(sec):
    first = first_cited(sec, False)
    present = {"Tab": [], "Fig": []}
    for name in ("Tables", "Figure legends"):
        for st, t in sec.get(name, []):
            m = re.match(r"(Tab|Fig)\.[\s ](\d+)\s", t)
            if m and "aption" in st:
                present[m.group(1)].append(int(m.group(2)))
    return compare(first, present, "")


def check_supplementary(sec, folder):
    first = first_cited(sec, True)
    present, bad = {"Tab": [], "Fig": []}, []
    for _, t in sec.get("Supplementary material", []):
        m = re.match(r"(Tab|Fig)\. S(\d+) (\S+), ", t)
        if m:
            present[m.group(1)].append(int(m.group(2)))
            if not (folder / m.group(3)).exists():
                bad.append(f"{m.group(1)}. S{m.group(2)} is listed as {m.group(3)}, which is not in {folder.name}")
    more, note = compare(first, present, "S")
    return bad + more, note


def compare(first, present, s):
    bad = []
    for kind in ("Tab", "Fig"):
        seq, have = first[kind], present[kind]
        if seq != list(range(1, len(seq) + 1)):
            bad.append(f"{kind}. {s} first cited in the order {seq}")
        if have != sorted(have):
            bad.append(f"{kind}. {s} listed out of order: {have}")
        bad += [f"{kind}. {s}{n} is cited but absent" for n in seq if n not in have]
        bad += [f"{kind}. {s}{n} is present but never cited" for n in have if n not in seq]
    return bad, "; ".join(f"{k}. {s} {v}" for k, v in first.items())


def check_layout(docx, paras):
    heads = [re.sub(r"^[\d.]+\s*", "", t.strip()) for st, t in paras if st == "Heading1"]
    bad = []
    if heads[-len(END):] != END:
        bad.append(f"the file ends with the sections {heads[-len(END):]}, not {END}")
    names = zipfile.ZipFile(docx).namelist()
    xml = zipfile.ZipFile(docx).read("word/document.xml")
    if b"<w:drawing" in xml or b"<w:pict" in xml:
        bad.append("a picture is still inside the main text file")
    size = docx.stat().st_size
    if size > SIZE_MAX:
        bad.append(f"the file is {size / 1e6:.2f} Mb, over {SIZE_MAX / 1e6} Mb")
    if any(n.startswith("word/fonts/") for n in names):
        bad.append("embedded fonts are still in the file")
    return bad, f"{size / 1e6:.2f} Mb, sections end {heads[-len(END):]}"


def sentences(text):
    text = ABBREVIATION.sub(lambda m: m.group(0).replace(".", "․"), text)
    return [s.replace("․", ".") for s in re.split(r"(?<=[.?!])[\s ]+(?=[A-Z“\"(])", text) if s.strip()]


def check_prose(sec):
    bad = []
    for name in PROSE:
        for st, t in sec.get(name, []):
            # a heading, or the list of terms under an equation, is not a sentence
            if st.startswith("Heading") or not t.strip() or t.startswith("Where"):
                continue
            if "—" in t or "±" in INTERVAL.sub("", t):
                bad.append(f"{name}: an em-dash or a plus or minus sign in {t[:70]!r}")
            m = re.search(r"\d per cent", t)
            if m:
                bad.append(f"{name}: 'per cent' after a numeral in {t[max(0, m.start() - 40):m.end() + 10]!r}")
            for s in sentences(t):
                core = re.sub(r"“[^”]*”", "", STATISTIC.sub("", CITATION.sub("", s)))
                n = sum(1 for word in core.split() if re.search(r"\w", word))
                if n > SENTENCE_MAX:
                    bad.append(f"{name}: a sentence of {n} words, {s[:90]!r}")
    return bad, f"ceiling {SENTENCE_MAX} words"


def run(docx, words):
    docx = Path(docx).resolve()
    dated = re.search(r"-(\d{8})\.docx$", docx.name)
    tag = f"-{dated.group(1)}" if dated else ""  # the master Manuscript.docx has no date
    here = docx.parent
    source, supplement = here / f"Manuscript{tag}.qmd", here / f"Online-Resources{tag}.qmd"
    folder = here / f"Supplementary{tag}"
    paras = base.paragraphs(docx)
    sec = base.sections(paras)
    files = [f for f in (docx, source, supplement, here / f"Cover-letter{tag}.qmd", folder / "manifest.tsv") if f.exists()]
    checks = [
        ("1 listed words", lambda: base.check_words(files, words)),
        ("2 abstract", lambda: check_abstract(sec)),
        ("3 glossary counts", lambda: base.check_glossary([(docx.name, "\n".join(t for _, t in paras))])),
        ("4 references", lambda: check_references(sec, source)),
        ("5 tables and figures", lambda: check_items(sec)),
        ("6 supplementary items", lambda: check_supplementary(sec, folder)),
        ("7 borrowed numbers in brackets", lambda: base.check_borrowed([(st, t) for n in PROSE for st, t in sec.get(n, [])])),
        ("8 layout", lambda: check_layout(docx, paras)),
        ("9 prose rules", lambda: check_prose(sec)),
    ]
    failed = []
    for name, check in checks:
        try:
            bad, note = check()
        except Exception as e:  # a check that cannot run counts as failed
            bad, note = [f"check could not run: {type(e).__name__}: {e}"], ""
        print(f"{'FAIL' if bad else 'PASS'}  {name}" + (f"  ({note})" if note else ""))
        for b in bad:
            print(f"      {b}")
        if bad:
            failed.append(name)
    print(f"{len(failed)} of {len(checks)} checks failed" if failed else f"all {len(checks)} checks passed")
    return failed


def selftest(docx, scratch, words):
    """Plant one fault per check in a fresh copy and require that check to fail."""
    docx, scratch = Path(docx).resolve(), Path(scratch).resolve()
    dated = re.search(r"-(\d{8})\.docx$", docx.name)
    tag = f"-{dated.group(1)}" if dated else ""  # the master Manuscript.docx has no date
    word = next(t.strip() for t in Path(words).read_text(encoding="utf8").splitlines() if t.strip() and not t.startswith("#"))
    long_sentence = " ".join(["The planted sentence ran"] + ["on"] * 34) + "."

    def in_docx(old, new):
        def plant(copy):
            f = copy / docx.name
            with zipfile.ZipFile(f) as z:
                parts = {n: z.read(n) for n in z.namelist()}
            xml = parts["word/document.xml"].decode("utf8")
            assert old in xml, f"selftest anchor {old!r} not found"
            parts["word/document.xml"] = xml.replace(old, new, 1).encode("utf8")
            with zipfile.ZipFile(f, "w", zipfile.ZIP_DEFLATED) as z:
                for n, data in parts.items():
                    z.writestr(n, data)
        return plant

    def in_source(copy):
        f = copy / f"Manuscript{tag}.qmd"
        f.write_text(f.read_text(encoding="utf8") + f"\n\nA planted line held {word} and cited [@planted2099].\n", encoding="utf8")

    faults = [
        ("1 listed words", in_source, "listed word"),
        ("2 abstract", in_docx("This study compared four", "In 987.65 cases this study compared four"), "987.65"),
        ("3 glossary counts", in_docx("This study compared four", "With five treatments, this study compared four"), "five treatments"),
        ("4 references", in_source, "works cited in"),
        ("5 tables and figures", in_docx("Tab. 1", "Tab. 9"), "9 is cited but absent"),
        ("6 supplementary items", lambda copy: next((copy / f"Supplementary{tag}").glob("Tab_S1.*")).unlink(), "Tab_S1."),
        ("7 borrowed numbers in brackets", in_docx("On Canada’s record", "As Table 2.4 gave, on Canada’s record"), "Table 2.4"),
        ("8 layout", in_docx(">Figure legends<", ">Legends<"), "Legends"),
        ("9 prose rules", in_docx("On Canada’s record", long_sentence + " On Canada’s record"), "planted sentence"),
    ]
    proved = 0
    for name, plant, marker in faults:
        copy = scratch / name.split()[0]
        shutil.rmtree(copy, ignore_errors=True)
        copy.mkdir(parents=True)
        for f in [q for q in (docx.parent / f"{n}{tag}.qmd" for n in ("Manuscript", "Online-Resources", "Cover-letter")) if q.exists()] + [docx]:
            shutil.copy(f, copy / f.name)
        shutil.copytree(docx.parent / f"Supplementary{tag}", copy / f"Supplementary{tag}")
        plant(copy)
        out = subprocess.run([sys.executable, __file__, str(copy / docx.name), "--words", str(words)], capture_output=True, text=True).stdout
        # the report of this check alone, from its FAIL line to the next check's line
        report = re.search(rf"FAIL  {re.escape(name)}.*?(?=\n(?:PASS|FAIL)  |\Z)", out, re.S)
        ok = bool(report) and marker in report.group(0)
        proved += ok
        print(f"{'proved' if ok else 'NOT PROVED'}  {name}")
    print(f"{proved} of {len(faults)} checks proved able to fail")
    return proved == len(faults)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("docx")
    ap.add_argument("--words", default=str(base.WORD_LIST))
    ap.add_argument("--selftest")
    a = ap.parse_args()
    if a.selftest:
        sys.exit(0 if selftest(a.docx, a.selftest, a.words) else 1)
    sys.exit(1 if run(a.docx, a.words) else 0)
