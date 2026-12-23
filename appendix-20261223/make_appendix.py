"""make_appendix.py IN_DIR OUT_DIR [PDF_DIR]: the editorial appendix of the Mikami edition (notation and glossary) as LaTeX.

  OUT_DIR/mikami1913_appendix_en.tex   for the XeLaTeX readers (fontspec; the Chinese and Japanese characters in Noto Serif
                                       CJK, Traditional Chinese forms for Chinese entries, Japanese forms for Japanese entries)
  PDF_DIR/mikami_appendix.tex          if PDF_DIR is given: the same for pdfLaTeX, the characters through glyphsource.sty
                                       (faces ZH and JA); PDF_DIR/text-zh.txt and text-ja.txt hold the characters each face needs

IN_DIR holds notation_en.tex, glossary_en.tsv and references.tsv. In the edition's repository:
  python appendix-20261223/make_appendix.py appendix-20261223 source
The page numbers of the print in both appendices are links (\\mikaP, defined in the readers; 23 December 2026).
Written with Claude Opus 5.5 (Anthropic) at effort max, 23 December 2026. CC0 1.0.
"""
import itertools
import pathlib
import re
import sys

A = pathlib.Path(sys.argv[1]) if len(sys.argv) > 2 else None
B = pathlib.Path(sys.argv[2]) if len(sys.argv) > 2 else None
P = pathlib.Path(sys.argv[3]) if len(sys.argv) > 3 else None


def rows_of(p):
    lines = p.read_text(encoding="utf-8").split("\n")
    lines = [l for l in lines if l.strip()]
    head = lines[0].split("\t")
    out = []
    for l in lines[1:]:
        v = l.split("\t")
        assert len(v) == len(head), (p.name, l[:80])
        out.append(dict(zip(head, v)))
    return out


def is_cjk(c):
    o = ord(c)
    return o >= 0x2E80 and not (0xE000 <= o < 0xF900)


SPECIAL = {"\\": r"\textbackslash{}", "{": r"\{", "}": r"\}", "$": r"\$", "&": r"\&", "%": r"\%", "#": r"\#", "_": r"\_",
           "^": r"\^{}", "~": r"\~{}"}


def quotes(s):
    """straight quotation marks to TeX's: opening after the start, a space or an opening bracket, closing elsewhere (an
    apostrophe inside a word, as in Wade-Giles ch'in, stays a closing mark)"""
    s = re.sub(r'(^|(?<=[\s(\[]))"', "``", s)
    s = s.replace('"', "''")
    return re.sub(r"(^|(?<=[\s(\[]))'", "`", s)


def latin(s):
    """escape TeX's special characters of a Latin run (quotation marks already set) and set number ranges with an en dash"""
    s = "".join(SPECIAL.get(c, c) for c in s)
    return re.sub(r"(?<=\d)-(?=\d)", "--", s)


def tex(s, lang, used):
    """a field: quotation marks set on the whole field, then Latin runs escaped and CJK runs wrapped in \\zhc{} or \\jac{}
    (by the row's language)"""
    out = []
    s = s.replace("\u25a1", "\ue000")     # the white square of a catalogue record (a character not given): \mikabox
    for cjk, grp in itertools.groupby(quotes(s), key=is_cjk):
        t = "".join(grp)
        if cjk:
            used.update(t)
            out.append("\\%sc{%s}" % (lang, t))
        else:
            out.append(latin(t).replace("\ue000", "\\mikabox{}"))
    return "".join(out)


LAST_PAGE = 347   # the last printed page of the book; \mikaP{N} (defined in the readers' preamble) leads to printed page N


def link(m):
    n = int(m.group(0))
    assert 1 <= n <= LAST_PAGE, n
    return "\\mikaP{%d}" % n


def pages(p):
    """the pages of the print where a term occurs, each a link to its page (23 Dec 2026)"""
    p = p.strip()
    if not p:
        return ""
    many = "," in p or "-" in p or "–" in p
    return ("pp.~" if many else "p.~") + re.sub(r"\d+", link, latin(p.replace("–", "-")))


# in Appendix A every page named with p.~ or pp.~ is a page of the print (read through on 23 Dec 2026): each becomes a link
PLIST = re.compile(r"(pp?\.~)(\d+(?:(?:--|–|, | and )\d+)*)")


def link_pages(t):
    return PLIST.sub(lambda m: m.group(1) + re.sub(r"\d+", link, m.group(2)), t)


SECTIONS = [("zh", "term", "Chinese terms"), ("zh", "title", "Chinese book titles"), ("ja", "term", "Japanese terms"),
            ("ja", "title", "Japanese book titles")]

INTRO_A = r"""\clearpage
\section*{Editorial appendix A: notation and conventions of the print}
\addcontentsline{toc}{section}{Editorial appendix A: notation and conventions of the print}
These two appendices are not part of Mikami's book. They were added to this edition on 23 December 2026 to help the reader
with the spellings, signs and book titles of the print, as the edition's standard asks for every edition: Appendix A explains
the notation and the typographic habits of the 1913 print; Appendix B lists the Chinese and Japanese technical terms and book
titles that Mikami gives in romanization, with their characters, their modern romanization and the sources these were taken
from. Both were written by Claude Opus 5.5 (Anthropic) at effort max on 22 and 23 December 2026, from the transcription, the
scan of the print and the sources named at the end of Appendix B; like the rest of this edition they are AI-produced and are
dedicated to the public domain (CC0 1.0). Mikami's own index, above, remains the guide to persons, places, dynasties and era
names.
"""

INTRO_B = r"""\clearpage
\section*{Editorial appendix B: glossary of Chinese and Japanese terms and book titles}
\addcontentsline{toc}{section}{Editorial appendix B: glossary of Chinese and Japanese terms and book titles}
The glossary has one entry for every Chinese or Japanese technical term and every book title that Mikami gives in
romanization, in the text, the notes, the chronology (chapter 23) and the index. Persons, places, dynasties, era names and
institutions are left to Mikami's index.

Each entry gives, in this order: the forms as printed (in bold; spellings of the index and variant spellings are gathered in
one entry); the characters, where a source opened for this glossary shows them for this word or title (Chinese in traditional
characters, Japanese titles in the form most catalogue records give); the modern romanization in italics (pinyin without tone
marks for Chinese, modified Hepburn with macrons for Japanese); an English rendering, where ``Mikami:'' quotes his own words
and ``ours:'' marks a plain rendering added here; the pages of the print (up to about ten, the index not counted); the
source that shows the characters, with the article, page or catalogue record and its revision or number; and a note where one
is needed. An entry without characters says in its note why none are given. The sources are described at the end of the
glossary.
"""


def entry(r, used):
    lang = r["lang"]
    forms = [f.strip() for f in r["printed"].split("|") if f.strip()]
    s = "\\glentry " + "; ".join("\\textbf{%s}" % tex(f, lang, used) for f in forms)
    if r["characters"].strip():
        s += "\\enspace " + tex(r["characters"].strip(), lang, used)
    if r["romanization"].strip():
        s += "\\enspace \\textit{%s}" % tex(r["romanization"].strip(), lang, used)
    s += "."
    if r["english"].strip():
        e = r["english"].strip()
        s += " " + tex(e, lang, used) + ("" if e.endswith((".", "?", "!")) else ".")
    if r["pages"].strip():
        s += " " + pages(r["pages"]) + "."
    if r["checked"].strip():
        s += " \\textit{Source:} " + tex(r["checked"].strip(), lang, used) + ("" if r["checked"].strip().endswith(".") else ".")
    if r["note"].strip():
        s += " \\textit{Note:} " + tex(r["note"].strip(), lang, used)
    return s + "\\par"


def glossary(used):
    rows = rows_of(A / "glossary_en.tsv")
    out = [INTRO_B, "\\begingroup\\small\\raggedright\\setlength{\\parindent}{0pt}\\setlength{\\parskip}{2.5pt plus 1pt}"
                    "\\def\\glentry{\\hangindent=1.6em\\hangafter=1 }"]
    n = 0
    for lang, kind, title in SECTIONS:
        sel = [r for r in rows if r["lang"] == lang and r["kind"] == kind]
        out.append("\\subsection*{%s (%d)}" % (title, len(sel)))
        for r in sel:
            out.append(entry(r, used[lang]))
            n += 1
    assert n == len(rows), (n, len(rows))
    out.append("\\endgroup")
    refs = rows_of(A / "references.tsv")
    out.append("\\subsection*{Sources of the glossary}")
    out.append("The sources are cited in the entries by the names below. Collaborative works (Wikipedia, Wikisource, "
               "Wiktionary) and library catalogues are cited by article, page or record and its revision or number; they "
               "were read through their public interfaces on 22 and 23 December 2026.")
    out.append("\\begin{description}\\small")
    for r in refs:
        out.append("\\item[%s] %s." % (latin(r["key"]), tex(r["citation"].rstrip("."), "zh", used["zh"])))
    out.append("\\end{description}")
    return "\n".join(out) + "\n"


def notation():
    t = (A / "notation_en.tex").read_text(encoding="utf-8")
    old = "\\section*{Notation and conventions of the print}\n"
    assert t.startswith(old)
    return t[len(old):]


def main():
    used = {"zh": set(), "ja": set()}
    body_a = link_pages(INTRO_A + notation())
    body_b = glossary(used)
    if A is None:
        sys.exit(__doc__)
    B.mkdir(parents=True, exist_ok=True)
    xe_fonts = (
        "% Fonts for the characters of the glossary (Noto Serif CJK, SIL Open Font License 1.1): Traditional Chinese forms for\n"
        "% Chinese entries, Japanese forms for Japanese entries.\n"
        "\\newfontfamily\\mikaZhFont{NotoSerifCJKsc-Regular.otf}[Script=CJK,Language=Chinese Traditional]\n"
        "\\newfontfamily\\mikaJaFont{NotoSerifCJKsc-Regular.otf}[Script=CJK,Language=Japanese]\n"
        "\\providecommand{\\zhc}[1]{{\\mikaZhFont\\XeTeXlinebreaklocale \"zh\"\\XeTeXlinebreakskip=0pt plus 1pt \\XeTeXgenerateactualtext=1 #1}}\n"
        "\\providecommand{\\jac}[1]{{\\mikaJaFont\\XeTeXlinebreaklocale \"ja\"\\XeTeXlinebreakskip=0pt plus 1pt \\XeTeXgenerateactualtext=1 #1}}\n"
        "\\providecommand{\\mikabox}{{\\mikaJaFont \u25a1}}\n")
    head = ("% Editorial appendix of the edition (23 December 2026): notation and glossary. Not part of Mikami's book.\n"
            "% Made by make_appendix.py (folder appendix-20261223 of the edition's repository) from notation_en.tex,\n"
            "% glossary_en.tsv and references.tsv. CC0 1.0.\n")
    (B / "mikami1913_appendix_en.tex").write_text(head + xe_fonts + body_a + body_b, encoding="utf-8", newline="\n")
    pdf_cmds = ("\\providecommand{\\zhc}[1]{{\\GlyphFace{ZH}#1}}\n"
                "\\providecommand{\\jac}[1]{{\\GlyphFace{JA}#1}}\n"
                "\\providecommand{\\mikabox}{\\ensuremath{\\square}}\n")
    if P is not None:
        P.mkdir(parents=True, exist_ok=True)
        (P / "mikami_appendix.tex").write_text(head + pdf_cmds + body_a + body_b, encoding="utf-8", newline="\n")
        for lang in ("zh", "ja"):
            (P / ("text-%s.txt" % lang)).write_text("".join(sorted(used[lang])) + "\n", encoding="utf-8", newline="\n")
    print("entries written; CJK characters: zh %d, ja %d" % (len(used["zh"]), len(used["ja"])))


if __name__ == "__main__":
    main()
