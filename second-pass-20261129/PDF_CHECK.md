# Final PDF check

Reviewer: GPT-6 Astra, ChatGPT Pro mode, this run. Final changed-page inspections completed at 2026-11-29 18:40:37 UTC.

**Both readers pass the required build and rendered-page checks.** All selected pages have a dated pass tied to the final PDF digest. No layout correction remains pending.

## Settled builds

| Measure | English | Japanese |
|---|---:|---:|
| Final pass pair | 12–13 | 10–11 |
| Final pass completion, UTC | 2026-11-29 18:35:01 | 2026-11-29 18:36:39 |
| Reader pages | 419 | 405 |
| Overfull boxes | 1 | 1 |
| Largest overfull box | 1.09586 pt | 1.09586 pt |
| Boxes above 2 pt | 0 | 0 |
| Boxes above 10 pt | 0 | 0 |
| Missing-character warnings | 0 | 0 |
| Outstanding cross-reference warnings | 0 | 0 |

The final diagnostics are in `build_logs/en_13.json` and `build_logs/ja_11.json`, with the corresponding sanitized logs. The source SHA-256 recorded in each final build matches the delivered TeX file. The combined auxiliary/outlines/contents hash is unchanged across the final pass pair in each language. The sole small overfull box occurs on scan 286: English reader page 298 and Japanese reader page 290. Both were visually inspected and have clear margins and unobstructed formula content. There is no overflow exception above the specified ceiling.

## Visual method and complete required coverage

Full reader pages were rendered by Poppler at 110 dpi and inspected without cropping away margins, headers, footnotes or folios. Enlarged local rendering was used when a close spacing question required it. The selected sets include every first chapter page, every actual PDF page containing an image, every index page, both vector-diagram pages, every source page containing a minipage, identified dense mathematical layouts, and distributed front/body/end pages. The coverage classes overlap; their counts should not be added.

| Selection reason | English pages | Japanese pages |
|---|---:|---:|
| Chapter opening | 47 | 47 |
| Figure or glyph crop | 75 | 74 |
| Index | 54 | 49 |
| Vector layout | 2 | 2 |
| Side-by-side/minipage layout | 66 | 64 |
| Targeted mathematical/layout risk | 70 | 67 |
| Distributed sample, front or end matter | 36 | 35 |
| **Distinct selected pages, all passed** | **245** | **235** |

`PDF_PAGES_en.tsv` and `PDF_PAGES_ja.tsv` list every reader page, its physical scan association, selection reasons, final PDF hash, inspection date, verdict and specific finding. `PDF_OUTLINE_en.json` and `PDF_OUTLINE_ja.json` contain all 50 bookmark entries per reader: two parts, 47 chapters and the index.

After each rebuild, the refresh procedure renders all previously inspected pages again and compares their entire RGB pixel buffers. A previous pass is retained only for an exactly identical rendering. Changed pages, and every earlier non-pass page, require a new visual judgment. `PDF_BUILD_REFRESH.tsv` records these comparisons; `pdf_review_history/` retains prior ledgers. On the last rebuild, only scans 160 and 169 changed in each reader; both were freshly inspected and passed. The current ledger’s PDF digest always identifies the final file, even when an identical page retains an earlier visual-inspection date.

## Defects found and resolved

- **Original and editorial notes:** original numeric note sequences are preserved. Inline editorial notes use a separate E-prefixed counter; standalone notes following displays appear as adjacent small paragraphs. Both Japanese prefixes, 編者注 and 編集注, are handled. The complete source inventory contains 136 editorial footnotes in each language, with 117 編者注 and 19 編集注 in Japanese. Global changes C3392–C3393 and C3408–C3409 were separately reread. Original notes, editorial markers and dense note blocks were checked throughout the selected pages.
- **Original minipage footnote:** the original note on scan 321 is placed through its original numeric mark and note text, rather than a default minipage letter. C3394–C3395 record the relocation; C3407 repairs the English space consumed after a bare footnote marker. Both readers’ resulting pages pass.
- **Contents and bookmarks:** C3410–C3411 widen the contents page-number column. Mathematical headings retain π, the exponent n and the five squared indexed quantities in bookmark text through C3396–C3405. Both contents pages and the final outlines were checked.
- **Misaligned figure/table panels:** paragraph boundaries and top anchors were corrected on scans 32, 41, 42, 87, 100, 101, 116, 160, 244, 271, 293, 300, 306, 309 and 330. These repairs preserve all text, equations, table cells and figure content. Each is logged and separately reread against the native scan. The final left/right arrangements pass in both languages.
- **Coefficient stacks:** the alignment and lower shared intervals on scans 253, 255 and 256 were checked against the native print and the rendered readers. The final layouts preserve column structure and distinct rules; C3373–C3378 record the later refinements on scans 253 and 255.
- **Isolated continuation lines:** the second English diagram on scan 311 was reduced to 0.82 of its available width (C3438), keeping the complete final formula on the page. Three Japanese crops on scan 110 were reduced proportionally (C3441–C3443); all array groups, the final clause and both notes now fit together and remain legible. The English scan-110 continuation contains the complete final array group and related text and is retained.
- **Footnote table separation:** C3446–C3447 add space between the distinct original tables on scan 169. The final English reader page 171 and Japanese reader page 170 show a clear gap, with intact rules, entries and note numbers.

Dense determinant arrays, pi expansions, nested fractions, long decimal strings, rod/glyph crops, index reference runs and uncertain-reading annotations were checked on their selected rendered pages. All image-bearing pages were included, not only the chapter-opening sample. The complete index in both languages was inspected, including all continuation pages.

## Retained layout conventions

The readers remain reflowed editions with physical scan boundaries, not facsimiles. Short continuations, especially in the index, are retained where the next scan marker begins a new page; D005 documents this choice. No equation, table entry or wording was altered merely to eliminate an overflow. Gray backgrounds and uneven ink in retained source crops reflect the supplied scans; labels and figure boundaries were checked for completeness and legibility.

The title pages, original rights pages and closing edition notes remain unchanged in text. Their exact comparison against the supplied sources is recorded by the final artifact audit. Blank leaves and the final copy-specific label are represented according to the established edition convention.
