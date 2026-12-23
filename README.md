# Yoshio Mikami, *The Development of Mathematics in China and Japan* (1913)

A complete transcription of the English text of Yoshio Mikami's book (Leipzig: B. G. Teubner, 1913; *Abhandlungen zur
Geschichte der mathematischen Wissenschaften*, Heft XXX), page by page, with the figures cropped from the scan, and a
Japanese translation. Both were read a second time against the scan on 28–29 November 2026. On 23 December 2026 an
editorial appendix was added to the English readers: the notation and conventions of the print, and a glossary of the
Chinese and Japanese terms and book titles with their characters and sources.

- **Reader:** [mikami1913_en.pdf](mikami1913_en.pdf), 452 pages, with a linked table of contents: the diplomatic
  edition, the text as printed, misprints included, without editorial notes, followed by the editorial appendix.
- **Reader with notes:** [mikami1913_en-notes.pdf](mikami1913_en-notes.pdf), 467 pages: the same text with the second
  pass's editorial notes on the misprints and the marks [? …] of readings not decided, and the editorial appendix.
- **Japanese translation (日本語訳):** [mikami1913_ja.pdf](mikami1913_ja.pdf), 401 pages, without notes, and
  [mikami1913_ja-notes.pdf](mikami1913_ja-notes.pdf), 405 pages, with them; LaTeX sources
  [source/mikami1913_ja.tex](source/mikami1913_ja.tex) and [source/mikami1913_ja-notes.tex](source/mikami1913_ja-notes.tex)
  (XeLaTeX, fonts Noto Serif and Harano Aji Mincho).
- **LaTeX source:** [source/mikami1913_en.tex](source/mikami1913_en.tex) and
  [source/mikami1913_en-notes.tex](source/mikami1913_en-notes.tex) with the images in `source/img/`; both input the
  appendix, [source/mikami1913_appendix_en.tex](source/mikami1913_appendix_en.tex), at their end. Compile with XeLaTeX
  (fonts: Noto Serif, and Noto Serif CJK SC, file `NotoSerifCJKsc-Regular.otf`, for the characters of the glossary); run
  it three times for the table of contents and the references.
- **Editorial appendix and the check of 23 December 2026:** [appendix-20261223/](appendix-20261223/): the glossary
  and notation as tables and LaTeX, their sources, the script that makes the appendix, and the record of the two
  transcription errors corrected that day ([CHANGES.tsv](appendix-20261223/CHANGES.tsv)).
- **Links (23 December 2026):** [links-20261223/](links-20261223/): in all four readers Mikami's table of contents,
  every page number of his index, the text's references to its own pages and the page numbers of the editorial appendix lead
  to their pages, and links are shown in a quiet blue. Made by macro and program; no word changed, and the text of every page
  is the same as before.
- **Records of the second pass:** [second-pass-20261129/](second-pass-20261129/): every correction with its old and new
  text, reason and evidence ([CORRECTIONS.tsv](second-pass-20261129/CORRECTIONS.tsv)), the second readings, the checks
  and the decisions.

## Contents

Part I, *The Chinese Mathematics*, chapters 1–21: from the earliest period, the *Chou-pei* and the *Chiu-chang
Suan-shu* to Ch'in Chiu-shao, Li Yeh, Yang Hui and Chu Shih-chieh, the Ming dynasty, the arrival of European
mathematics, and later work on equations, π and infinite series.

Part II, *The Japanese Mathematics*, chapters 22–47: a general view and chronology of Japanese mathematics, Seki's
determinants, values of π, spherical volume and surface, Kurushima, Ajima, Aida, Shiraishi, Sakabe-Kawai, the *yenri*,
magic squares, the catenary, Hagiwara, the skew surface, and a notice of historical studies. An index follows.

## The edition

Transcribed from a scan of the University of Michigan copy digitized by Google (366 PDF pages). Each page of the reader
starts with a grey line giving the PDF page and the printed page number, so passages can be checked against the scan.
Running heads, page numbers and the scanner's marks are left out of the text.

PDF pages 1–269 were AI-transcribed with OpenAI models at reasoning effort ultra in June–August 2026 and collated against the scan by the
transcribing model. PDF pages 270–366 were AI-transcribed by Claude Opus 5.5 (Anthropic) at effort max, Message Batches API, in October 2026 from the scan,
page image by page image, and compared word for word with the Internet Archive text of the same printing.

The Japanese translation follows the English text page by page and keeps Mikami's romanization of names and titles. Pages 1–269 were AI-translated with OpenAI models at reasoning effort ultra in June–August 2026, pages 270–366 by Claude Opus 5.5 (Anthropic) at effort max, Message Batches API, in October 2026.

**The second pass (28–29 November 2026).** Every page of the English was read a second time against the scan by
GPT-6.0 Astra (OpenAI) in ChatGPT Pro mode: the words, romanization and punctuation, every Chinese and Japanese
character, every formula and table, and the figures, of which 36 of the 113 images were cropped anew from the scan
(3 of them new; [FIGURES.tsv](second-pass-20261129/FIGURES.tsv)). The Japanese translation was then read
against the corrected English. Each of the 1,085 English and 2,362 Japanese correction records was read a second time;
the records are an edit history, so a later refinement counts as a record of its own. Mikami's spelling, romanization
and misprints are kept as printed; where a misprint would mislead the reader, the second pass explains it in a note.

**Two readers in each language.** The readers `mikami1913_en.pdf` and `mikami1913_ja.pdf` are the diplomatic edition:
the text as printed and its translation, without notes. The readers with notes add, in each language, the second
pass's 136 editorial footnotes (numbered E1, E2, …), its 81 notes in the text (75 paragraphs and 6 in small type), its
32 notes on misprints and on the scanned copy (its labels, stamps and shelfmarks), and the transcriber's 10 marks [? …]
of readings not decided. These notes are AI writing. The diplomatic sources are made from the sources with notes by
[mikami_diplomatic_20261129.py](second-pass-20261129/diplomatic/mikami_diplomatic_20261129.py), which removes each
note by its markup, takes the spacing around it from the text the second pass received (commit `aa7a742` of this
repository), and checks that no text of the transcription is lost; [REMOVALS_en.tsv](second-pass-20261129/diplomatic/REMOVALS_en.tsv)
and [REMOVALS_ja.tsv](second-pass-20261129/diplomatic/REMOVALS_ja.tsv) list every removal. The sources with notes are
the second pass's own, with a closing paragraph on the second pass and one layout fix: the title blocks get the line
spacing of their own size ([mikami_final_sources_20261129.py](second-pass-20261129/diplomatic/mikami_final_sources_20261129.py)).

## Status

The transcription and the Japanese translation cover the whole book (all 366 scan pages) and have been read twice
against the scan, the second time on 28–29 November 2026. They were made by AI models under the coordination of
Floris Alderliefste, who takes responsibility for them.

Proofreading status, 23 December 2026: Claude Opus 5.5 (Anthropic) at effort max checked on the scan sixteen places
that the work on the glossary had marked as doubtful (nine book titles in the chronology of chapter 23, pages 176–191,
and seven English words). Two were transcription errors and are corrected in the English and the Japanese text:
*Darui Shōsa Shinjutsu* (p. 182) and *Kansai Shōchū Rekisho* (p. 188). Nine are printed as transcribed. In five titles
a letter that looks like u may be a broken a; they are kept as transcribed and listed in the
[appendix folder](appendix-20261223/README.md). This was a check of these places only, not a new reading of the book.

## Rights

Yoshio Mikami (1875–1950) published the book in 1913; the text is in the public domain. The transcription and this
edition are dedicated to the public domain under [CC0 1.0](LICENSE).

---

[Sponsor this work](https://github.com/sponsors/KokunoYumeto)
