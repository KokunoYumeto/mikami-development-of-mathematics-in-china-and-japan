# Final artifact audit

Status: **PASS**. 2026-11-29 18:49:03 UTC.

This is a consistency audit of the delivered artifacts and their records. It does not replace the native-scan readings, mathematical checks or visual judgments documented separately.

## Verified gates

- Reverified all 546 original manifest entries.
- Verified 366 ordered English page records followed by 366 ordered Japanese records, with matching progress entries and CHECK_RECORD sections.
- Verified all 3447 correction records, their evidence, individual second readings and current row digests.
- Verified 15 correction-category migrations and 10 event-category migrations against both retained hashes.
- Replayed every TeX correction at its recorded line number from the supplied originals; the resulting text matches both delivered sources exactly after normalizing the original line endings.
- Compared the complete title pages, original copyright pages, and closing edition/rights notices with the supplied sources: exact text preserved.
- Verified all 110 original asset names and all three new assets; every changed or new asset has a correction record, and every asset has a figure verdict.
- Verified the latest source hashes, stable cross-reference hashes, PDF outlines, complete required visual-coverage ledgers, and absence of overflows above 2 pt or missing glyphs.
- Parsed all delivered JSON/JSONL files and checked delivered text, PDF text/dictionaries and image metadata for absolute local paths and email addresses.

## Final readers

| Reader | Pages | Selected visual passes | Chapters | Image pages | Index pages | Maximum overfull |
|---|---:|---:|---:|---:|---:|---:|
| en | 419 | 245 | 47 | 75 | 54 | 1.09586 pt |
| ja | 405 | 235 | 47 | 74 | 49 | 1.09586 pt |

## Scope and traceability

The mathematical-event ledger distinguishes computations, proof checks, re-use checks, background readings and refutations. A recorded background reading is not a proof. Medium-confidence readings remain explicitly qualified; no automatic normalization removes uncertain or inconsistent historical forms.

DELIVERY_MANIFEST.tsv records the SHA-256 and byte count of every delivered file except the manifest itself. The packaging script excludes the supplied scans, old records, OCR, glossary directory, original manifest, temporary renderings, bytecode and nested ZIPs.

To reproduce this audit, use the original supplied archive with `python3 scripts/final_audit.py --original INPUT.zip`. Add `--write` to regenerate the audit reports and delivery manifest. Add `--package OUTPUT.zip` to verify an already-created archive against its embedded manifest.
