"""Diplomatic sources of Mikami's book (the rule of 29 Nov 2026: an edition of a historical text has a diplomatic
reader, the text as printed and its translation, with no AI notes; the notes go into a separate reader). From the second
pass's final sources (GPT-6.0 Astra, ChatGPT Pro mode; 28-29 Nov 2026), which keep the misprints of the 1913 printing and
explain them in editorial notes, this writes mikami1913_en-diplomatic.tex and mikami1913_ja-diplomatic.tex, removing
every construct of the editorial apparatus by its own syntax:
- PARA: a paragraph opened by "\\noindent\\textit{Editorial note:}" (or 編集注, 編者注), to its "\\par", or to the
  blank line that ends it where that comes first;
- GROUP: "{\\footnotesize\\emph{Editorial note.} ...}" (or 編集注, 編者注), with a "\\par" right after it;
- FOOT: a \\footnote whose text begins "Editorial note" / 編集注 / 編者注 (the E-numbered editorial footnotes);
- SCANDETAIL: every \\scandetail{...} (notes on misprints, and descriptions of the scanned copy: labels, stamps);
- UNCLEAR: every \\unclear{...} (the transcriber's marks [? ...] of readings not decided, with its remarks);
- MIKAEDITORIALNOTE: any direct use of \\mikaEditorialNote{...}.
A line left empty (or holding only \\noindent or \\par) goes with its construct, and the white space between the text
before and the text after is the one the source the second pass received has there, where that place is found there
exactly once; elsewhere the line is simply removed. Mikami's own footnotes, the printed text with its misprints, the page
lines, the title page and the closing section on the edition (credits) stay; that section's sentence on the [? ...]
marks is pointed to the reader with notes. As a safety net the note macros are redefined to print nothing.
Checks, each fatal: no construct left in the body; every note marker left in the body stands as it does in the received
source (the Japanese title page and closing section); every 40-character stretch of the final source that the received
source also has is still in the output, unless it touches a removed construct and the white space around it.
Session 5c7e951b fork 1, Claude Opus 5.5 at effort max (v1 29 Nov 2026 ~19:3x UTC cut notes found through
CORRECTIONS.tsv and ate a backslash where the diff placed an insertion ambiguously; this v2 of ~19:55 UTC cuts by syntax).
usage: python -X utf8 -I -B mikami_diplomatic_20261129.py RETURN_DIR RECEIVED OUT_DIR
RETURN_DIR holds sources/mikami1913_{en,ja}.tex as the second pass returned them (in the repository: the reader-with-notes
sources source/mikami1913_{en,ja}-notes.tex, less the closing credit paragraph); RECEIVED is a folder with
mikami1913_{en,ja}.tex as the second pass received them (commit aa7a742, source/) or the prompt's ZIP."""
import pathlib
import re
import sys
import zipfile

RET, ZIP, OUT = pathlib.Path(sys.argv[1]), sys.argv[2], pathlib.Path(sys.argv[3])
B = "\\"
MARK = re.compile(r"Editorial note|編集注|編者注")
PARA = [B + "noindent" + B + "textit{Editorial note:}", B + "noindent" + B + "textit{編集注", B + "noindent" + B + "textit{編者注"]
GROUP = ["{" + B + "footnotesize" + B + "emph{Editorial note.}", "{" + B + "footnotesize" + B + "emph{編集注",
         "{" + B + "footnotesize" + B + "emph{編者注"]
FOOT = re.compile(re.escape(B) + r"footnote(?:\[[^\]]*\])?\{(?=Editorial note|編集注|編者注)")
MACROS = ["scandetail", "unclear", "mikaEditorialNote"]
DOTS = "[?~" + B + "dots]"
UNCLEAR_SENTENCE = {
    "en": ("Readings the transcriber could not decide are marked " + DOTS + ".",
           "Readings the transcriber could not decide are marked " + DOTS + " in the reader with notes, mikami1913"
           + B + "_en-notes.pdf."),
    "ja": ("判読できなかった箇所は " + DOTS + " で示す。",
           "判読できなかった箇所は、注付きの版 mikami1913" + B + "_ja-notes.pdf で " + DOTS + " で示す。"),
}
# white space set by hand where the received source has the place but no lookup finds it (key: language and the note's
# offset in the final source), each read on the three texts (received, final, diplomatic), 29 Nov 2026 ~20:1x UTC
OVERRIDE = {
    ("ja", 384848): ("\n", "the received source has the display, then a newline, then 関係 (1), (2) から in the same "
                           "paragraph; the second pass changed the comma to 、, so the text after is not found"),
}
SAFETY = ("% Diplomatic reader: the editorial notes, the descriptions of the scanned copy and the marks of readings not\n"
          "% decided print nothing (none is left in the text; this is a safety net).\n"
          + B + "renewcommand{" + B + "mikaEditorialNote}[1]{}\n" + B + "renewcommand{" + B + "scandetail}[1]{}\n"
          + B + "renewcommand{" + B + "unclear}[1]{}\n")

received = {}  # the sources the second pass received: those of commit aa7a742 of the edition's repository
if pathlib.Path(ZIP).is_dir():
    for lang in ("en", "ja"):
        received[lang] = (pathlib.Path(ZIP) / f"mikami1913_{lang}.tex").read_bytes().decode("utf-8").replace("\r\n", "\n")
else:
    with zipfile.ZipFile(ZIP) as z:
        for n in z.namelist():
            for lang in ("en", "ja"):
                if n.endswith(f"sources/mikami1913_{lang}.tex"):
                    received[lang] = z.read(n).decode("utf-8").replace("\r\n", "\n")  # sent with CRLF; finals are LF


TAB, LF = chr(9), chr(10)


def esc(x):
    """A TSV cell: backslashes doubled, newlines and tabs written as their escapes."""
    return str(x).replace(chr(92), chr(92) * 2).replace(LF, chr(92) + "n").replace(TAB, chr(92) + "t")


def close_brace(t, i):
    """Index just after the brace group that opens at t[i] == '{'."""
    assert t[i] == "{", t[i:i + 20]
    depth, k = 0, i
    while k < len(t):
        if t[k] == B:
            k += 2
            continue
        if t[k] == "{":
            depth += 1
        elif t[k] == "}":
            depth -= 1
            if depth == 0:
                return k + 1
        k += 1
    raise ValueError("unbalanced at %d" % i)


def par_end(t, i):
    """End of the paragraph note that opens at i: just after its \\par, or at the blank line, whichever comes first."""
    k = i
    while True:
        p = t.find(B + "par", k)
        if p < 0 or not t[p + 4:p + 5].isalpha():  # \par itself, not \paragraph or \parbox
            break
        k = p + 4
    q = t.find("\n\n", i)
    ends = [x for x in ((p + 4) if p >= 0 else -1, q) if x >= 0]
    return min(ends)


def constructs(t, body):
    found = []
    for s in PARA:
        for m in re.finditer(re.escape(s), t):
            if m.start() > body:
                found.append(("PARA", m.start(), par_end(t, m.start())))
    for s in GROUP:
        for m in re.finditer(re.escape(s), t):
            if m.start() > body:
                e = close_brace(t, m.start())
                if t.startswith(B + "par", e) and not t[e + 4:e + 5].isalpha():
                    e += 4
                found.append(("GROUP", m.start(), e))
    for m in FOOT.finditer(t):
        if m.start() > body:
            found.append(("FOOT", m.start(), close_brace(t, m.end() - 1)))
    for mac in MACROS:
        for m in re.finditer(re.escape(B + mac + "{"), t):
            if m.start() > body:
                found.append((mac.upper(), m.start(), close_brace(t, m.end() - 1)))
    found.sort(key=lambda c: (c[1], -c[2]))
    out = []
    for c in found:
        if out and c[1] < out[-1][2]:
            assert c[2] <= out[-1][2], ("overlapping constructs", c, out[-1])
            continue  # inside another construct (an \unclear in a note): goes with it
        out.append(c)
    for kind, a, e in out:
        assert B + "scanpage" not in t[a:e], ("a note across a page line", kind, t[a:a + 80])
    return out


def line_of(t, a, e):
    L = t.rfind("\n", 0, a) + 1
    R = t.find("\n", e)
    return L, (R if R >= 0 else len(t))


def whole_line(t, a, e):
    L, R = line_of(t, a, e)
    return (t[L:a] + t[e:R]).strip() in ("", B + "noindent", B + "par")


OUT.mkdir(parents=True, exist_ok=True)
for lang in ("en", "ja"):
    final = (RET / f"sources/mikami1913_{lang}.tex").read_text(encoding="utf-8")
    orig = received[lang]
    body = final.find(B + "begin{document}")
    cons = constructs(final, body)
    kinds = {}
    for c in cons:
        kinds[c[0]] = kinds.get(c[0], 0) + 1
    # zones, in the coordinates of the final source: what a removal may touch
    zones = []
    for kind, a, e in cons:
        if whole_line(final, a, e):
            L, R = line_of(final, a, e)
            zs = len(final[:L].rstrip())
            rest = final[R:]
            ze = R + (len(rest) - len(rest.lstrip()))
            zones.append((zs, ze))
        else:
            zones.append((a, e))
    zones.append((body, body))  # the safety net goes in just before \begin{document}
    s = final.find(UNCLEAR_SENTENCE[lang][0])
    zones.append((s, s + len(UNCLEAR_SENTENCE[lang][0])))  # the closing section's sentence, pointed to the notes
    # removal, from the last construct to the first, so that the text before each one is still the final source
    t = final
    sep_from_received = sep_default = 0
    record = []
    for kind, a, e in reversed(cons):
        if whole_line(t, a, e):
            L, R = line_of(t, a, e)
            remainder = (t[L:a] + t[e:R]).strip()
            x_end = len(t[:L].rstrip())
            after = t[R:]
            y_start = R + (len(after) - len(after.lstrip()))
            for n in (30, 20, 12):  # the received text there, from the longest context that is found exactly once
                xs, ys = t[max(0, x_end - n):x_end], t[y_start:y_start + n]
                hits = list(re.finditer(re.escape(xs) + r"(\s*)" + re.escape(ys), orig))
                if len(hits) == 1:
                    break
            how = "line, white space as received"
            if (lang, a) in OVERRIDE:
                sep, why = OVERRIDE[(lang, a)]
                record.append((kind, a, "line, white space set by hand: " + why, remainder, t[x_end:L] + "|" + t[R:y_start], sep, "", ""))
                t = t[:x_end] + sep + t[y_start:]
                sep_from_received += 1
                continue
            if len(hits) != 1:
                # the second pass changed the text on one side: the white space the received source has before the
                # text after the note, or else after the text before it (each found exactly once)
                # (the character next to that white space in the received source must be the one next to it here:
                # the last of the text before, a closing \endgroup of the second pass's set aside, or the first of
                # the text after)
                x_core = t[:x_end]
                while x_core.endswith(B + "endgroup"):
                    x_core = x_core[:-len(B + "endgroup")].rstrip()
                x_last, y_first = x_core[-1:], t[y_start:y_start + 1]
                for n in (30, 24, 18, 12):
                    hits = [h for h in re.finditer(r"(\s*)" + re.escape(t[y_start:y_start + n]), orig)]
                    hits = [h for h in hits if h.start() > 0 and orig[h.start() - 1] == x_last] if len(hits) == 1 else []
                    if len(hits) == 1:
                        how = "line, white space as received before the text after"
                        xs, ys = "", t[y_start:y_start + n]
                        break
                else:
                    for n in (30, 24, 18, 12):
                        hits = [h for h in re.finditer(re.escape(t[max(0, x_end - n):x_end]) + r"(\s*)", orig)]
                        hits = [h for h in hits if orig[h.end():h.end() + 1] == y_first] if len(hits) == 1 else []
                        if len(hits) == 1:
                            how = "line, white space as received after the text before"
                            xs, ys = t[max(0, x_end - n):x_end], ""
                            break
            if len(hits) == 1:
                sep = hits[0].group(1)
                record.append((kind, a, how, remainder, t[x_end:L] + "|" + t[R:y_start], sep, xs, ys))
                t = t[:x_end] + sep + t[y_start:]
                sep_from_received += 1
            else:
                record.append((kind, a, f"line removed (received matches: {len(hits)})", remainder, t[x_end:L] + "|" + t[R:y_start], "", xs, ys))
                t = t[:L] + t[min(R + 1, len(t)):]
                sep_default += 1
        else:
            record.append((kind, a, "inline", "", "", "", t[max(0, a - 30):a], t[e:e + 30]))
            t = t[:a] + t[e:]
    # the closing section's sentence on the [? ...] marks
    old, new = UNCLEAR_SENTENCE[lang]
    assert t.count(old) == 1, (lang, "closing sentence", t.count(old))
    t = t.replace(old, new)
    # safety net, just before \begin{document}
    k = t.find(B + "begin{document}")
    t = t[:k] + SAFETY + t[k:]
    assert t.count(B + "documentclass") == 1 and t.rstrip().endswith(B + "end{document}"), lang
    # checks
    nb = t.find(B + "begin{document}")
    left = constructs(t, nb)
    assert not left, (lang, "constructs left", left[:3])
    for m in MARK.finditer(t, nb):
        ctx = t[max(0, m.start() - 25):m.end() + 25]
        assert ctx in orig, (lang, "a note marker left that the received source does not have", ctx)
    marks_left = len(list(MARK.finditer(t, nb)))
    want = {final[k:k + 40] for k in range(0, len(final) - 40)} & {orig[k:k + 40] for k in range(0, len(orig) - 40)}
    have = {t[k:k + 40] for k in range(0, len(t) - 40)}
    lost = [k for k in range(0, len(final) - 40)
            if final[k:k + 40] in want and final[k:k + 40] not in have
            and not any(k < ze and k + 40 > zs for zs, ze in zones)]
    del want, have
    print(f"{lang}: removed {len(cons)} constructs {kinds}; white space from the received source at {sep_from_received}"
          f" lines, line simply removed at {sep_default}; note markers left (as received) {marks_left};"
          f" received text lost outside the removed constructs: {len(lost)} windows")
    for k in lost[:10]:
        print("   LOST:", repr(final[max(0, k - 30):k + 70]))
    assert not lost, (lang, "received text lost")
    (OUT / f"mikami1913_{lang}-diplomatic.tex").write_bytes(t.encode("utf-8"))
    with open(OUT / f"REMOVALS_{lang}.tsv", "w", encoding="utf-8", newline="\n") as f:
        f.write("kind\toffset_in_final_source\thow\tline_remainder\twhite_space_around_(before|after)\twhite_space_put\ttext_before\ttext_after\n")
        for r in sorted(record, key=lambda r: r[1]):
            f.write(TAB.join(esc(x) for x in r) + LF)
print("both diplomatic sources written to", OUT)
