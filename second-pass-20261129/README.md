# Mikami second pass — completed editions and audit record

The English transcription has been read against all 366 supplied scan pages, followed by the Japanese translation against the corrected English, in one sequential review stream. Every correction has a separate second-reading record. Both corrected sources build with XeLaTeX, their cross-references have settled, and the required rendered-page checks are complete.

## Readers and coverage

| Measure | English | Japanese |
|---|---:|---:|
| Physical scan pages reviewed and recorded | 366 | 366 |
| Page-specific reviews with no correction row | 73 | 10 |
| Correction rows, including later refinements | 1,085 | 2,362 |
| Final reader PDF pages | 419 | 405 |
| Selected reader pages visually checked and passed | 245 | 235 |
| Chapter openings checked | 47 | 47 |
| Reader pages containing image assets checked | 75 | 74 |
| Index reader pages checked | 54 | 49 |
| Overfull boxes above 2 pt | 0 | 0 |
| Missing-character warnings in final build | 0 | 0 |

The page counts distinguish the 366 physical scans from the reflowed reader pagination. All 366 scans have review records in each language, including blank leaves and copy-specific front or end matter. Each source has 364 explicit scan markers; the genuinely blank scans 4 and 8 retain their established treatment without invented body text. All existing scan markers, labels and original image filenames are retained. The editions preserve scan boundaries, so some short index continuations have substantial white space. Decision D005 explains this layout convention.

The no-change counts refer to page-specific correction rows. Global preamble changes are recorded as PDF page 0 and are excluded from that count. Correction rows are an edit history: a refinement, reversal or withdrawal remains visible as a separate recorded operation. The total is not a count of distinct original errors.

## What the package contains

| File or directory | Purpose |
|---|---|
| `sources/mikami1913_en.tex` | Complete corrected English transcription. |
| `sources/mikami1913_ja.tex` | Complete corrected Japanese translation. |
| `sources/img/` | All 113 required figure and glyph assets used by the editions. |
| `pdf/` | The two final readers built from the delivered sources. |
| `CORRECTIONS.tsv` | One row per change, with old/new text or crop description, locus, reason, evidence, category and second-reading confidence. Stable correction IDs C0001 onward are the row positions excluding the header. |
| `SECOND_READ.tsv`, `SECOND_READ.md` | Individual second-reading verdicts, dates, scan regions, findings and correction-row hashes, with the page-level audit narrative. |
| `CHECK_RECORD.md`, `review_records.jsonl` | All 732 ordered page reviews, totals, notation conventions and review findings. |
| `FIGURES.tsv` | A verdict and explanation for every required asset. |
| `TERMS_ja.md` | 250 book-specific terminology entries and their reasons, governed by the supplied Japanese standards where applicable. |
| `CHECK_EVENTS.tsv`, `COMPUTATIONS.json` | Mathematical check events and structured calculation results. |
| `PDF_CHECK.md`, `PDF_PAGES_en.tsv`, `PDF_PAGES_ja.tsv` | Final build and visual-QA report, complete per-reader-page selection, dates, verdicts and findings. |
| `PDF_OUTLINE_en.json`, `PDF_OUTLINE_ja.json` | The final bookmark outlines: two parts, 47 chapters and the index in each reader. |
| `PDF_BUILD_REFRESH.tsv`, `pdf_review_history/` | Previous visual ledgers and exact rendered-pixel comparisons across rebuilds. |
| `RECURRENCE_SEARCH.md`, `RECURRENCE_FRAGMENTS.tsv`, `RECURRENCE_FAMILIES.tsv` | Findings from both-source searches of repeated edits and recurring error families. |
| `SECOND_READ_FLAGS.md`, `OPEN_DECISIONS.md` | Candidates raised during the review, their final dispositions, and decisions on cases not fully settled by the prompt. |
| `build_logs/`, `BUILD_ENVIRONMENT.md` | Sanitized build logs, source/reference hashes, diagnostics and the software dependencies used. |
| `METADATA_NORMALIZATION.tsv`, `EVENT_METADATA_NORMALIZATION.tsv`, `REVIEW_AMENDMENTS.tsv` | Transparent metadata corrections, including old/new fields and hashes. No original review date is silently replaced. |
| `progress.log`, `checkpoints.tsv`, `work_pauses.tsv` | Sequential progress, immutable checkpoint receipts and confirmed execution outages. |
| `manifest_verification.json`, recovery records | Verification of the original 546-entry manifest and the documented recovery checks. |
| `FINAL_AUDIT.md`, `FINAL_AUDIT.json`, `DELIVERY_MANIFEST.tsv` | Final consistency checks and the byte count and SHA-256 of every delivered file except the delivery manifest itself. |
| `scripts/` | Page-review, second-reading, calculation, recurrence-search, build, PDF-QA, metadata and packaging/audit programs. |

## Corrections and their second readings

There are **3,447 correction rows**: 3,409 TeX edits, 36 image-asset changes or additions, and two terminology-table refinements. Replaying the 1,049 English and 2,360 Japanese TeX edits at their recorded line numbers from the original supplied sources reproduces the final texts exactly, after normalizing the input line endings. This checks that there are no unrecorded TeX edits in the delivery.

| Correction category | Rows |
|---|---:|
| Reading | 202 |
| Character | 31 |
| Formula | 149 |
| Table | 105 |
| Figure | 84 |
| Translation | 1,621 |
| Misprint of the original noted | 370 |
| Typesetting | 765 |
| Structure | 120 |
| **Total** | **3,447** |

The second reading records 3,197 confirmed rows, 242 amended rows and eight withdrawn rows. All 3,447 current row hashes are verified. Confidence is high for 3,396 rows and medium for 51; none remains pending. Medium confidence identifies damaged print or a qualified reading or interpretation. It does not mean that the place was skipped. Those qualifications remain visible in the sources and the individual audit records; outside historical information was not used to manufacture certainty.

The English retains Mikami’s spelling, romanization, notation and printed misprints. Where a printed mathematical or textual error would mislead the reader, the edition distinguishes the retained text from an editorial explanation. Japanese corrections carry the corresponding mathematical quantities, names, qualifications and editorial information. The supplied title pages, original copyright pages, and complete closing credits and rights notices are unchanged in text in both languages.

## Figures and mathematical checks

The 110 original asset names are all retained. Of those assets, 77 remain unchanged and 33 were recropped. Three new assets restore the cover monogram, the Michigan bookplate and the particular printed zero symbol on scan 102. FIGURES.tsv therefore records 77 kept assets, 35 recropped assets and one replaced representation. Required assets are included even when unchanged, under the deliverable exception documented in D001; the supplied scans, OCR, historical job records, terminology files and original manifest are excluded.

CHECK_EVENTS.tsv contains 1,030 uniquely identified events: 443 computations or formal certificates, 225 targeted proof checks, three independent re-proofs by the same sequential reviewer, 242 uses rechecked in this run, 105 background readings without a fault found, and 12 refutations linked to refined statements. These labels describe the work actually performed. A background reading is not presented as a new proof, and a numerical example is not treated as a general theorem. The relevant calculation scripts and symbolic or numerical results are included.

The recurrence review searches both complete sources. Its final tables contain 894 repeated literal edit-fragment families and 27 named families, covering romanization, characters and glyphs, mathematical notation, note placement, table/figure layout, terminology, bibliography, Japanese boundaries and retained misprints. A surviving fragment is a locator, not an instruction to replace every occurrence; the scan and each local context decide the reading.

## Build and verification

Use XeLaTeX with Noto Serif, Noto Sans, Harano Aji Mincho and Harano Aji Gothic. A complete TeX Live installation with xeCJK, AMS mathematics, TikZ, graphicx and hyperref supplies the required packages. BUILD_ENVIRONMENT.md records the compatible software used in this run and the source addresses and hashes of downloaded dependencies. No external historical source was used to decide a book reading.

From `sources/`, run each command twice, or repeat until the cross-reference warnings disappear:

```sh
xelatex -interaction=nonstopmode -halt-on-error mikami1913_en.tex
xelatex -interaction=nonstopmode -halt-on-error mikami1913_en.tex
xelatex -interaction=nonstopmode -halt-on-error mikami1913_ja.tex
xelatex -interaction=nonstopmode -halt-on-error mikami1913_ja.tex
```

Alternatively, from the package root:

```sh
python3 scripts/build.py en --passes 2
python3 scripts/build.py ja --passes 2
```

The final recorded passes are English 12–13 and Japanese 10–11. The reference hashes match between successive final passes. Each final log has one 1.09586 pt overfull box on scan 286, below the required 2 pt ceiling; both rendered occurrences pass visual inspection. There are no missing-character or outstanding cross-reference warnings.

The visual review covers every chapter opening, image page and index page, plus vector diagrams, all source minipage layouts, mathematical risk pages, and distributed front/body/end samples. A prior visual pass is carried to a new PDF only after the new full-page rendering has exactly identical RGB pixels. Changed pages are inspected again. This is why the final ledgers can retain earlier inspection dates while identifying the final PDF hashes.

The auxiliary review and audit scripts use Python 3, Pillow and PyMuPDF; the calculation scripts additionally use SymPy and mpmath, and PDF rendering uses Poppler. Native-scan review helpers require the separately supplied `scans/` directory. The editions themselves build from the delivered `sources/` directory and its assets without the scan archive.

To verify the completed record against the supplied original archive:

```sh
python3 scripts/final_audit.py --original INPUT.zip
```

To verify a packaged delivery as well, append `--package OUTPUT.zip`. The final audit checks source replay, all correction hashes and metadata migrations, assets, unchanged notices, build/QA consistency, structured-file parsing, privacy and package membership. It does not substitute for the visual judgments recorded during this model’s review.

## Source of record and scope

Mikami, Y. (1913). *The development of mathematics in China and Japan*. B. G. Teubner. (*Abhandlungen zur Geschichte der mathematischen Wissenschaften*, Vol. 30).

The sole reading authority is the supplied set of 366 University of Michigan scan images, digitized by Google, identified by Internet Archive item `DevelopmentOfMat01MikaUMic`. Scan filename suffix NNNN corresponds to physical PDF page NNNN + 1. The supplied OCR and prior production records were used only as locators or leads. This package is a checked transcription and translation with explicit editorial notes, not a modernized historical text or a facsimile.
