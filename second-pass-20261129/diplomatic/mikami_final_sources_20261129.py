"""The four sources of the Mikami edition after its second pass, each with a closing credit for the second pass:
mikami1913_en.tex and mikami1913_ja.tex (diplomatic: the text as printed, no editorial notes; the main readers) and
mikami1913_en-notes.tex and mikami1913_ja-notes.tex (the run's sources with its editorial notes). Writes them, with the
images, into BUILD_DIR. Session 5c7e951b fork 1, Claude Opus 5.5 at effort max.
usage: python -X utf8 -I -B mikami_final_sources_20261129.py RETURN_DIR DIP_DIR BUILD_DIR"""
import pathlib
import shutil
import sys

RET, DIP, OUT = (pathlib.Path(a) for a in sys.argv[1:4])
B = "\\"
CREDIT = {
    ("en", "dip"): (
        "On 28--29 November 2026 every page of the transcription was read a second time against the scan by GPT-6.0 Astra "
        "(OpenAI) in ChatGPT Pro mode, with the formulas, tables and figures checked; each of its 1,085 correction records "
        "was read a second time. The misprints of the 1913 printing are kept as printed. This reader is the diplomatic "
        "edition: the text as printed, without the editorial notes and without the marks of readings not decided; both "
        "are in the reader with notes, mikami1913\\_en-notes.pdf."),
    ("en", "notes"): (
        "On 28--29 November 2026 every page of the transcription was read a second time against the scan by GPT-6.0 Astra "
        "(OpenAI) in ChatGPT Pro mode, with the formulas, tables and figures checked; each of its 1,085 correction records "
        "was read a second time. The misprints of the 1913 printing are kept as printed. This reader carries the second "
        "pass's editorial notes on them (footnotes numbered E1, E2, \\ldots, and notes in small type), which are AI "
        "writing. The diplomatic edition, without them, is mikami1913\\_en.pdf."),
    ("ja", "dip"): (
        "2026年11月28--29日、GPT-6.0 Astra（OpenAI、ChatGPT Pro モード）が日本語訳全頁を訂正後の英文と照合し、"
        "2,362件の訂正記録を残した（各訂正を再読）。1913年版の誤植は印刷どおりに残す。本書は印刷どおりの本文を収めた"
        "ディプロマティック版であり、編集注と判読未決の印 [?~\\dots] を含まない。これらは注付きの版 "
        "mikami1913\\_ja-notes.pdf にある。"),
    ("ja", "notes"): (
        "2026年11月28--29日、GPT-6.0 Astra（OpenAI、ChatGPT Pro モード）が日本語訳全頁を訂正後の英文と照合し、"
        "2,362件の訂正記録を残した（各訂正を再読）。1913年版の誤植は印刷どおりに残す。本書には誤植についての編集注"
        "（E1、E2…の脚注と小さな活字の注）を収める。これは AI による記述である。編集注を含まない版は mikami1913\\_ja.pdf。"),
}
import re  # noqa: E402

# A layout fix (29 Nov 2026 ~20:2x UTC, seen on the rendered title page): the second pass set the three title blocks of
# each language as "{\LARGE A\\ B\\ C}" with the paragraph ended after the group, so the lines kept the normal-size
# line spacing and overprinted each other. A \par before the group closes gives them their own; the text is unchanged.
TITLE = re.compile(r"(?m)^\{" + re.escape(B) + r"(?:Large|LARGE|large|huge|Huge)\b(?:[^{}]|\{[^{}]*\})*?"
                   + re.escape(B + B) + r"(?:[^{}]|\{[^{}]*\})*?\}")


def title_par(t):
    out, k, n = [], 0, 0
    for m in TITLE.finditer(t):
        s = m.group(0)
        if not s[:-1].rstrip().endswith(B + "par"):
            out.append(t[k:m.end() - 1] + B + "par}")
            k = m.end()
            n += 1
    out.append(t[k:])
    assert n == 3, ("title blocks", n)
    return "".join(out)


if OUT.exists():
    shutil.rmtree(OUT)
shutil.copytree(RET / "sources", OUT)
for lang in ("en", "ja"):
    for kind, src in (("dip", DIP / f"mikami1913_{lang}-diplomatic.tex"), ("notes", RET / f"sources/mikami1913_{lang}.tex")):
        t = title_par(src.read_text(encoding="utf-8"))
        end = B + "end{document}"
        assert t.rstrip().endswith(end), (lang, kind)
        i = t.rstrip().rfind(end)
        t = t[:i].rstrip("\n") + "\n\n" + CREDIT[(lang, kind)] + "\n" + t[i:]
        name = f"mikami1913_{lang}.tex" if kind == "dip" else f"mikami1913_{lang}-notes.tex"
        (OUT / name).write_bytes(t.encode("utf-8"))
        print("wrote", name)
