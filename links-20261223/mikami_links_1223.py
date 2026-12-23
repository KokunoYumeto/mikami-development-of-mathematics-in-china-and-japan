"""Links in the Mikami edition: his contents, his index and the text's references to its own pages lead to their pages, and
links are set in a quiet colour instead of being invisible (fork 1 5c7e951b, Claude Opus 5.5 at effort max, 23 Dec 2026; main's
request of ~12:40 UTC, at the user's word: "make them navigable").

Input: IN_DIR/mikami1913_{en,en-notes,ja,ja-notes}.tex, the sources of commit 5a234b1 (LF). Output: OUT_DIR, same names (LF).
Everything is done by macro and program; no word of the text changes:
  1. hyperref without hidelinks; colorlinks in one quiet colour (mikalink).
  2. \\scanpage sets two link targets at the top of every page: mikascan.NNNN, and for a printed page mikapage.N (printed page N
     is scan page N+14 for N = 1 to 347, checked against the page descriptions; pages V to X are scans 0009 to 0014).
  3. \\mikaP{N} prints N as a link to mikapage.N.
  4. \\tocline and \\toclinewide (Mikami's own contents, scan pages 0013 and 0014): the title and the page number lead to the page.
  5. The index (from INDEX. / 索引。 to scan page 0362): every page number at the end of an entry is wrapped in \\mikaP.
  6. The text's references to its own pages are wrapped in \\mikaP: (see p. 201), (given on p. 164), the editorial notes'
     "printed page N" / "printed p. N" / 印刷頁N, and （201頁参照）, （164頁に掲げた）.

    python -I -X utf8 -B mikami_links_1223.py IN_DIR OUT_DIR REPORT.json    # writes OUT_DIR/*.tex and prints what it wrapped
"""
import json
import re
import pathlib
import sys

sys.stdout.reconfigure(encoding="utf-8")
GH, OUT, REPORT = (pathlib.Path(a) for a in sys.argv[1:4]) if len(sys.argv) == 4 else sys.exit(__doc__)
NAMES = ["en", "en-notes", "ja", "ja-notes"]
LAST = 347          # the last printed page
OFFSET = 14         # printed page N is scan page N+14

BLOCK = r"""% Links (23 Dec 2026): each scan page is a link target, mikascan.NNNN, and each printed page also mikapage.N (printed page N
% is scan page N+14; pages V to X are scans 0009 to 0014). \mikaP{N} leads to printed page N: Mikami's contents and index and
% the references of the text to pages of this book use it. Links are set in a quiet colour instead of being hidden.
\definecolor{mikalink}{RGB}{38,79,120}
\hypersetup{colorlinks=true,linkcolor=mikalink,urlcolor=mikalink,citecolor=mikalink,filecolor=mikalink,menucolor=mikalink,runcolor=mikalink}
\newcommand{\mikaTarget}[1]{\hypertarget{mikapage.#1}{}}
\newcommand{\mikaAnchors}[1]{\hypertarget{mikascan.#1}{}%
  \ifnum#1>14 \ifnum#1<362 \edef\mikaPg{\the\numexpr#1-14\relax}\expandafter\mikaTarget\expandafter{\mikaPg}\fi\fi
  \ifnum#1>8 \ifnum#1<15 \edef\mikaPg{\ifcase\numexpr#1-8\relax\or V\or VI\or VII\or VIII\or IX\or X\fi}%
    \expandafter\mikaTarget\expandafter{\mikaPg}\fi\fi}
\newcommand{\mikaP}[1]{\hyperlink{mikapage.#1}{#1}}
"""

TOC_OLD = r"\newcommand{\tocline}[2]{\noindent\parbox[t]{0.82\linewidth}{#1}\dotfill #2\par}"
TOC_NEW = r"\newcommand{\tocline}[2]{\noindent\parbox[t]{0.82\linewidth}{\hyperlink{mikapage.#2}{#1}}\dotfill \mikaP{#2}\par}"
TOCW_OLD = r"\newcommand{\toclinewide}[2]{\noindent\parbox[t]{0.86\linewidth}{#1}\dotfill #2\par}"
TOCW_NEW = r"\newcommand{\toclinewide}[2]{\noindent\parbox[t]{0.86\linewidth}{\hyperlink{mikapage.#2}{#1}}\dotfill \mikaP{#2}\par}"

# the self-references: (pattern with one group, the page number), expected count per file
SELF = {
    "en": [(r"\(see p\. (\d+)\)", 1), (r"\(given on p\. (\d+)\)", 1)],
    "ja": [(r"（(\d+)頁参照）", 1), (r"（(\d+)頁に掲げた）", 1)],
}
SELF["en-notes"] = SELF["en"] + [(r"printed page (\d+)", None), (r"printed p\. (\d+)", None)]
SELF["ja-notes"] = SELF["ja"] + [(r"印刷頁\s*(\d+)", None)]

SEP = r"(?:\s*[,，、;]\s*|\.\s+|\s+to\s+|\s+|\s*(?:---|--|—|–|-|〜|～)\s*|\s*から\s*)"


def check_offset(t):
    """Every page description that names a printed page agrees with N+14."""
    bad = []
    for s, d in re.findall(r"\\scanpage\{(\d{4})\}\{([^}]*)\}", t):
        m = re.search(r"(?:printed page|印刷頁)\s*(\d+)", d)
        if m and int(s) != int(m.group(1)) + OFFSET:
            bad.append((s, d))
    assert not bad, bad


def mask_scanpages(t):
    """The same text with the arguments of \\scanpage and the comments blanked, so that nothing is wrapped there."""
    t2 = re.sub(r"\\scanpage\{\d{4}\}\{[^}]*\}", lambda m: " " * len(m.group(0)), t)
    return re.sub(r"(?m)(?<!\\)%.*$", lambda m: " " * len(m.group(0)), t2)


def wrap_at(t, spans):
    """Wrap the given (start, end) spans of digits in \\mikaP{...}, from the end so the offsets hold."""
    for a, b in sorted(spans, reverse=True):
        assert t[a:b].isdigit(), t[a - 20:b + 20]
        t = t[:a] + "\\mikaP{" + t[a:b] + "}" + t[b:]
    return t


def index_spans(t, name, review):
    a = t.index("INDEX.") if "INDEX." in t else t.index("索引。")
    b = t.index("\\scanpage{0362}")
    region = t[a:b]
    masked = mask_scanpages(region)
    # a doubt mark or an editorial note among the numbers (notes editions) is skipped over
    masked = re.sub(r"\\(?:unclear|footnote)\{(?:[^{}]|\{[^{}]*\})*\}", lambda m: " " * len(m.group(0)), masked)
    spans, entries = [], 0
    for m in re.finditer(r"\\par", masked):
        seg_end = m.start()
        seg_start = masked.rfind("\\par", 0, seg_end)
        seg_start = 0 if seg_start < 0 else seg_start + 4
        seg = masked[seg_start:seg_end]
        # strip a closing stop or comma, then take numbers from the end while they are pages
        core = re.sub(r"[\s.。,、]+$", "", seg)
        nums = []
        pos = len(core)
        while True:
            mm = re.search(r"(\d+)$", core[:pos])
            if not mm:
                break
            n = int(mm.group(1))
            if not 1 <= n <= LAST:
                break
            st = mm.start(1)
            sep = re.search(SEP + r"$", core[:st])
            nums.append((st, pos, sep.group(0) if sep else ""))
            if not sep:
                break
            pos = sep.start()
        if not nums:
            continue
        # the first separator (before the first number) must be a real one: a comma, a stop, 、, or a space after a word
        first_sep = nums[-1][2]
        if not first_sep:
            nums = nums[:-1]   # a number glued to a word is part of the word
            if not nums:
                continue
            first_sep = nums[-1][2]
        entries += 1
        vals = [int(core[s:e]) for s, e, _ in reversed(nums)]
        head = core[:nums[-1][0] - len(first_sep)].strip()
        if vals != sorted(vals) or re.search(r"\d$", head) or (first_sep.strip() == "" and not re.search(r"[}\w]$", head)):
            review.append({"file": name, "entry": re.sub(r"\s+", " ", seg.strip())[:150], "pages": vals})
        for s, e, _ in nums:
            spans.append((a + seg_start + s, a + seg_start + e))
    return spans, entries


def main():
    report, review = {}, []
    for name in NAMES:
        t = (GH / f"mikami1913_{name}.tex").read_text(encoding="utf-8")
        assert "\r" not in t
        check_offset(t)
        r = {}
        # 1-4: the preamble
        assert t.count("\\usepackage[hidelinks]{hyperref}") == 1
        t = t.replace("\\usepackage[hidelinks]{hyperref}", "\\usepackage{hyperref}")
        old = "\\noindent{\\footnotesize\\color{gray}PDF"
        assert t.count(old) == 1, (name, t.count(old))
        t = t.replace(old, "\\noindent\\mikaAnchors{#1}{\\footnotesize\\color{gray}PDF")
        for o, n in ((TOC_OLD, TOC_NEW), (TOCW_OLD, TOCW_NEW)):
            assert t.count(o) == 1, (name, o)
            t = t.replace(o, n)
        k = t.index("\n", t.index("\\newcommand{\\scanpage}")) + 1
        t = t[:k] + BLOCK + t[k:]
        # the contents: every page argument must be a page that has a target
        tocpages = re.findall(r"^\\tocline\{.*\}\{([^{}]+)\}$", t, flags=re.M)
        assert len(tocpages) == 53 and all(p in ("V", "VI", "IX") or 1 <= int(p) <= LAST for p in tocpages), tocpages
        r["contents lines"] = len(tocpages)
        # 5: the index
        spans, entries = index_spans(t, name, review)
        r["index entries with pages"] = entries
        r["index page numbers"] = len(spans)
        t = wrap_at(t, spans)
        # 6: the text's own page references (outside the index, the \scanpage arguments and comments)
        a = t.index("\\begin{document}")
        b = t.index("\\end{document}")   # the index too: the editorial note in it names a printed page
        masked = mask_scanpages(t)
        sp, found = [], []
        for pat, want in SELF[name]:
            hits = [m for m in re.finditer(pat, masked[a:b])]
            if want is not None:
                assert len(hits) == want, (name, pat, len(hits))
            for m in hits:
                n = int(m.group(1))
                assert 1 <= n <= LAST, (name, pat, n)
                sp.append((a + m.start(1), a + m.end(1)))
                found.append(re.sub(r"\s+", " ", masked[a + m.start() - 30:a + m.end() + 10]).strip())
        t = wrap_at(t, sp)
        r["references in the text"] = len(sp)
        r["references"] = found
        (OUT / f"mikami1913_{name}.tex").write_text(t, encoding="utf-8", newline="\n")
        report[name] = r
    REPORT.write_text(json.dumps({"report": report, "review": review}, ensure_ascii=False, indent=1),
                                                encoding="utf-8")
    print(json.dumps(report, ensure_ascii=False, indent=1))
    print("index entries to look at:", len(review))
    for x in review:
        print("  ", x["file"], x["pages"], "|", x["entry"])


if __name__ == "__main__":
    main()
