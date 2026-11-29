# Decisions made during the second pass

## D001 — Required editions and the no-duplicate-source rule

The prompt both prohibits unchanged attached files in returned ZIPs and explicitly requires the complete corrected sources and all shared figure assets, building as they stand. The explicit deliverable exception (transcriptions, translations, editions, notes, programs and figures always go in) governs: the edition source files and all required image assets will be included, even where a particular asset remains unchanged. The attached scans, OCR, old records, glossary and manifest will not be repackaged. Verification results are new work.

## D002 — Scan-page inventory

Both supplied TeX sources have 361 `scanpage` sections, not the 362 text pages mentioned in the prompt. The missing markers are 1, 2, 3, 4 and 8. Each scan page will nevertheless receive its own review section in both languages. Any printed matter actually omitted will be restored on visual evidence; genuinely blank pages need no invented text.

## D003 — Image evidence and reproducibility

Temporary viewing crops are derived from the supplied scan and are excluded from the returned ZIP under the no-source-copy rule. Evidence records give the scan filename, scan coordinates when a targeted enlargement is used, and the observed reading. The scripts recreate temporary crops from the supplied archive. Required new or corrected figure assets remain in the edition.

## D004 — Review attribution

The requested reviewer label is used in the check-event schema. No unperformed independent re-proof or computation will be asserted. A second reading of a correction is recorded separately from its initial discovery.

## D005 — Running heads, gathering signatures and copy-specific marks

Case: the supplied readers use physical-scan markers and reflowed pages, rather than reproducing repeating running heads, printed folios and gathering signatures in the body. The scan also contains manuscript marks and digitization overlays.

Options: duplicate all such furniture as body text, or retain the reader's established separation between book text and page identification while checking the furniture as part of the image.

Decision: retain the established scanpage layout. Check original running heads and folios for page identity; do not insert repeating heads, gathering signatures or digitizer overlays into the continuous text. Original chapter and section headings, substantive printed front matter, captions and all authorial notes remain subject to exact transcription. An otherwise blank physical leaf is described when its only visible content is a copy-specific stamp or bookplate. Manuscript signatures on printed pages are provenance marks, not additions to Mikami's text. This distinction preserves the requested edition structure and the book's authorial text; it does not claim that a reflowed reader is a facsimile.

## D006 — Execution outage and the checkpoint work clock

The execution environment was first confirmed unavailable at 2026-11-29 00:01:54 UTC and confirmed available again at 00:32:09 UTC. Repeated attempts during this interval could neither inspect images nor edit files. No further page was certified. The workspace returned intact through English page 110. The saved checkpoint was verified by SHA-256 and ZIP integrity, and replaying every subsequent English source correction from that checkpoint reproduced the surviving source exactly. Subsequent recrops were also checked against their scan coordinates where recorded in parseable form; see ENVIRONMENT_RECHECK.json. Restoring an older source over this verified intact work would discard surviving corrections, so it was not done.

The checkpoint instruction specifies 45 minutes of work. The alternatives were to count the blocked interval as work and create a late checkpoint immediately, or to pause that work clock during the confirmed outage. The latter was chosen: no extra checkpoint is created for the interruption itself. The 30-minute 15-second pause is recorded in work_pauses.tsv and added to checkpoint due times. Checkpoint 02 is therefore due at 2026-11-29 00:38:31 UTC; checkpoint 03 at 01:23:31 UTC. The first saved checkpoint remains unchanged.

## D007 — Working-volume capacity

The working volume filled during the first JA270 correction-row append. A reproducible restore cache was removed; no checkpoint was changed. The active work tree was moved to an available temporary volume, verifying all 588 file hashes before and after. The incomplete 99-byte row was discarded and all eight source edits were reversed and replayed through the normal writer. A free-space guard now refuses a page commit before any writes when fewer than 16 MB are available. Work continued during recovery, so the 45-minute work schedule is unchanged.

## D008 — Evident prose misprints in translation

The English transcription must retain every printed misprint. The Japanese must communicate the same intended sentence, which does not require reproducing malformed English spelling as Japanese prose. An unambiguous mechanical English misspelling or transposition in ordinary prose is translated by its evident sense, with the printed form and decision recorded in CORRECTIONS.tsv. Mathematical quantities, formulas, debatable names, and uncertain historical claims remain as printed and receive an explicit note when necessary. PDF155 prints “1th8 century”: the English retains it and the Japanese renders “十八世紀”. This is a transposition of the ordinal suffix, not an independently inferred date.

## D009 — Second executor outage and complete checkpoint recovery

The restored executor had no earlier work tree. Checkpoint 19 and the original attached ZIP were transferred as bytes, retaining their file identities. No Library text extraction of either attachment was used. All 546 original manifest entries were reverified locally and checkpoint 19 was overlaid. This implements the explicit recovery instruction; all post-checkpoint work is repeated against the scans. The conservative confirmed outage interval, 14:02:17–15:55:57 UTC, is excluded from work time under D006. Checkpoint 20 is consequently due at 16:02:11 UTC; no extra interruption checkpoint is made.

## D010 — Editorial and original footnotes

Original numeric notes must not be renumbered by added commentary. The preamble classifies only notes whose bodies begin with Editorial note, 編者注, or 編集注; their words remain unchanged. Inline editorial notes use a separate E counter reset at each scan-page marker. Standalone editorial notes after displays are set beside the relevant display as small paragraphs, avoiding isolated superscript-only lines. Original notes and explicit original numeric marks continue through the original LaTeX mechanism. The original note in the PDF321 figure-side paragraph was moved outside its minipage using a paired mark/text, preserving its place and numeric label.

Rendered QA found that 19 earlier Japanese footnotes begin 編集注, while 117 begin 編者注. Both headings now use the same editorial mechanism; their wording is unchanged. The corresponding 136 English footnotes all begin Editorial note. This inventory was checked in both complete sources.
