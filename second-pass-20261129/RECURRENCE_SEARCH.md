# Final recurrence search

Status: complete. The final reproducible run at 2026-11-29 18:35:05 UTC searched both delivered source texts and produced **894 repeated literal edit-fragment families** and **27 named error families**. The tables are RECURRENCE_FRAGMENTS.tsv and RECURRENCE_FAMILIES.tsv; run `python3 scripts/recurrence.py` to reproduce them.

The historical entries below record how candidates were discovered and resolved. All later source corrections have individual second-reading verdicts. No automatic global substitution is inferred merely from a surviving old fragment: the same letter, punctuation mark, exponent or word can be correct in another printed context. The complete native-page reviews and local second readings govern those retained occurrences.

Final inventory checks: both sources have zero double-comma substitutes and zero bare original footnote markers followed by Latin text that could consume a word space. English has 136 editorial footnotes; Japanese has 117 beginning 編者注 and 19 beginning 編集注. All are handled by the final note dispatcher. Japanese has five double-ellipsis strings: two on scan 51, and one each on 52, 206 and 251, with the individual dispositions recorded below. English has none. The Japanese source has no remaining untranslated Biographical Notices, Biographical Collections, Sui Records or T'ang Records occurrences.

## Final layout-family follow-up

The rendered review exposed a repeated missing paragraph boundary before minipage pairs. Both sources were searched for every `noindent` minipage start, examining preceding prose, display endings, scan markers and explicit paragraph commands. Repairs on scans 32, 41, 42, 87, 100, 101, 116, 160, 244, 271, 293, 300, 306, 309 and 330 are individually recorded and separately reread. The final readers pass all selected minipage pages.

The remaining starts on scans 57, 68, 209, 253 and 264 follow completed displays; their renders are aligned. Starts on 322, 324 and 326 follow scan-page breaks. The intentionally paired prose and figure on 301 is visually correct. The two footnote tables on 169 required additional separation, recorded in C3446–C3447 and confirmed in both final rendered pages. Explicit paragraph endings before 306, 309 and 330 are retained; a simple no-blank-line search alone would falsely flag them.

The original minipage-note family was resolved through C3394–C3395 and the following English whitespace repair C3407. Both Japanese editorial-note headings are recognized (C3408–C3409), and the contents number-column widths are corrected (C3410–C3411). Global macro changes were separately second-read at 2026-11-29 17:52:26 UTC. The final selected-page ledgers certify the resulting rendered layouts, not just successful compilation.

## Historical discovery and disposition record


## Hayashi article title — 2026-11-29 08:59:44 UTC

Search in both sources and TERMS_ja.md for `Brief History|日本数学小史|日本数学略史` found three English occurrences (PDF 12, 24, 343), Japanese 小史 at 12, untranslated English at 24, and 略史 at 343. TERMS has conflicting entries at its PDF 12 and 343 rows. Decision: retain the first established 日本数学小史 throughout. PDF 24 corrected during its native-scan audit; PDF 343 and the conflicting glossary entry are queued for that page’s second reading. English remains exactly as printed.

## Partial geographical-word replacements — 2026-11-29 09:42:30 UTC

Searched both source files for インドns, インドn and インドs. One occurrence, Japanese PDF 112, was a partial replacement of Indians; amended to インド人 against scan 0111. No English occurrence. Also reread all four touched paragraphs and removed the spaces inherited from replaced English words. Broader Japanese/Latin boundary scan remains in the final recurrence pass.

## Cross multiplication and Japanese ellipses — 2026-11-29 16:49:40 UTC

Both sources searched for cross multiplication / cross-multiplication / ijō / shajō / 交差乗法 / 交乗 / 斜乗. The index PDF347 groups printed pp.16,17,197,254,255: the general Japanese heading 交差乗法 is retained, while explicitly named shajō passages (PDF211,268,269 and index356) retain 斜乗; ijō at207/350 retains 交乗. The generic English heading does not erase the distinction between named methods. Native347 final column was reinspected.

Both sources searched for …… . English: none. Japanese: five occurrences, two at51 and one each at52,206,251. The native51 quotations had already been verified; native52 has printed omission dots after 800 (square) paces, native206 has them after symbols, and native251 prints “a multiple of” without dots. The Japanese251 dots supply the grammatical placeholder before の倍数, corresponding to the unexpressed object of English of; they are not a claim that omission dots occur in that scan. The four quotation omissions and this one grammatical placeholder are retained; none is an invented page-boundary continuation.

## Complete repeated-fragment and error-family search — 2026-11-29 16:55:46 UTC

The reproducible search script searches both full editions for every literal inserted/deleted/replaced fragment (up to 200 characters) repeated in at least two correction rows, and separately searches 25 named error families. RECURRENCE_FRAGMENTS.tsv records the correction IDs and all source-page occurrence counts for old and new forms; RECURRENCE_FAMILIES.tsv records the complete pattern and both-language page counts. The first run found 889 repeated fragments. These are locators, not blanket substitutions: a surviving single letter, exponent, punctuation mark or partial word is not itself evidence of an error. Each retained reading is governed by its native-page audit.

Reviewed remaining Japanese lexical hits: PDF39 われわれの前にある refers idiomatically to the work under discussion; PDF120 無名 modifies unnamed stars, not an anonymous manuscript; PDF329 捩れ modifies quadrilaterals, while the surface remains 斜曲面; PDF316 土着 describes native provincial origin, not the name of a mathematical school. 評価 at88 is appreciation and at221 is evaluation of area, not a numerical upper/lower bound. These do not require the replacements used in other contexts. General 正確/不正確, 段階, 絶対 and 計画 likewise retain their ordinary senses; the special inaccurate/accurate historical π labels and absolute-term terminology are separately corrected.

Latin fragments in Japanese: Chinese at129/130 belongs to Davis’s bibliographic title The Chinese; Japan at163 belongs to Harzer’s German title. Those original Western bibliographic titles remain identifiable. The degree/grade word pairs at116 preserve the original terminology distinction without equating the historical Chinese angular unit to a modern degree or gon. arc, chord and area hits elsewhere include mathematical commands and asset filenames. One residual English dynastic title was found at67: Sui Records is now Sui 王朝の記録 (C3406), independently reread. All remaining Biographical Notices / Biographical Collections / T’ang Records prose occurrences were already reconciled in C3345–C3356.

Diacritics, prime heights, multiplication points, decimal points, raised continuation dots, radical extents and index punctuation were searched throughout both sources. Retained local differences such as ō/o, ū/u, ü/ŭ and raised/baseline dots are deliberate readings of each occurrence, not normalized spellings. Coefficient stacks at253/255 were refined in C3373–C3378; ditto marks at354 in C3380–C3391. No double-comma substitute remains in either source.

The English editorial-quotation search parses complete footnote bodies and ignores math-mode prime marks before comparing opening/closing quotation marks. No unclosed editorial quotation remains. Editorial decimal ellipses on221 were recomputed and corrected in C3366–C3371.
