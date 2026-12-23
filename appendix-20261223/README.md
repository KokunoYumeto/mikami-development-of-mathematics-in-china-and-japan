# Editorial appendix and check of 23 December 2026

The two English readers end with an editorial appendix, added on 23 December 2026. It is not part of Mikami's book.

- **Appendix A, notation and conventions of the print** ([notation_en.tex](notation_en.tex)): Mikami's romanization of
  Chinese and Japanese, names of persons, type and punctuation, numbers, signs and symbols, abbreviations, and the chronology
  and the index, each with the pages where it occurs.
- **Appendix B, glossary** ([glossary_en.tsv](glossary_en.tsv), 747 entries: Chinese terms 144, Chinese book titles 151,
  Japanese terms 64, Japanese book titles 388). For every Chinese or Japanese technical term and book title that Mikami gives
  in romanization: the forms as printed, the characters where a source shows them for this word or title, the modern
  romanization (pinyin; modified Hepburn), an English rendering ("Mikami:" quotes his words, "ours:" is added), the pages, the
  source of the characters, and a note. 145 entries have no characters; the note of each says why. Persons, places, dynasties,
  era names and institutions are left to Mikami's own index.
- **Sources** ([references.tsv](references.tsv)): Chinese Wikisource (the classical texts and the bibliographies of the
  dynastic histories), English, Chinese and Japanese Wikipedia, Wiktionary, the Harvard Library catalogue, NDL Search
  (National Diet Library, with the database of pre-modern Japanese books of the National Institute of Japanese Literature)
  and CiNii Books, read through their public interfaces on 22 and 23 December 2026. Each entry cites the article, page or
  catalogue record it rests on, with its revision or number; the column `sources` of the table also quotes what was seen there.

Both were written by Claude Opus 5.5 (Anthropic) at effort max on 22 and 23 December 2026. The appendix in the readers is
made from these files by [make_appendix.py](make_appendix.py):

    python appendix-20261223/make_appendix.py appendix-20261223 source

It writes `source/mikami1913_appendix_en.tex`, which both English readers input at their end. The characters of the
glossary are set in Noto Serif CJK SC (SIL Open Font License 1.1), with the Traditional Chinese forms for Chinese entries
and the Japanese forms for Japanese entries.

## The check of 23 December 2026

While the glossary was made, sixteen places of the transcription looked doubtful: nine book titles in the chronology
(chapter 23) whose spelling differs from the index, and seven English words that look like misprints. Claude Opus 5.5
(Anthropic) at effort max checked each on the scan (the Internet Archive's PDF of the same Michigan copy, 366 pages), together
with the scan's own OCR text.

- **Two transcription errors, corrected** in both English readers and in the Japanese translation ([CHANGES.tsv](CHANGES.tsv)):
  *Darui Shōsa Shinjutsu* (printed p. 182; the transcription had Shōsū) and *Kansai Shōchū Rekisho* (p. 188; it had Kansui).
- **Printed so, kept:** the English words "striken" (p. 28), "uesd" (p. 29), "arrranged" (p. 73), "Catatogue" (p. 122),
  "beeing" and "datails" (p. 163) and "the celestial glove" (p. 186); the titles *Yōdai Shinzutsu* (p. 191; the index has
  Shinjutsu) and *Eijiku Occhinhō* (p. 184; the index has Otchinhō).
- **Uncertain, kept as transcribed:** in five titles the letter of the text looks like u where the index has a, and may be a
  broken a: *Kyōdui Benshiki* (p. 176), *Shimpen Sampō Kuisei-roku* and *Sumpō Tengen Shinan* (p. 182), *Honchō Sunkan*
  (p. 187) and *Jiroku Kunsho* (p. 188). The scan available is compressed; a sharper copy of these pages would settle them.
  The glossary gives both forms.

[OPEN_PLACES.tsv](OPEN_PLACES.tsv) lists every place of the transcription still in doubt, with its scan page: the readings
the second pass of November 2026 decided with medium confidence or left uncertain (from its
[CORRECTIONS.tsv](../second-pass-20261129/CORRECTIONS.tsv)), and these five.
