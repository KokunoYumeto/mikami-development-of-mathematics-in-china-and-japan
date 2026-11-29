# Second-reading candidates and their dispositions

The entries below preserve the candidates as originally raised. Their final dispositions are collected in the table at the end. All resulting source changes have separate second-reading records, and all required rendered checks, including the footnote dispatcher and coefficient stacks, are complete; see PDF_CHECK.md. Historical future-tense wording in the candidate list records when the issue was first raised, not outstanding work.

## Candidate noted during Japanese PDF83 review

Recheck the general water-surface interpolation in the original B formula at the later correction-reading phase. The printed B/(d/2)=m+(2w/d−1)(s−m) equals the two-frustum interpolation s+(2w/d−1)(m−s) for the supplied w=3d/4, but not for arbitrary water depth w in the upper half. The existing note and its numerical example are correct. Decide against the native image and the stated scope whether a supplementary general-formula qualification is needed; no English source edit was made during the Japanese pass.

## PDF 144: derivative bound in the new convergence note
The English editorial phrase “local convergence requires, for example” should be checked for necessity versus sufficiency. |T′(r)|<1 is sufficient, not necessary. For p(x)=(x−1)^3, T(x)=1/(x²−3x+3), T′(1)=1 but T(1+h)−1=h(1−h)/(1−h+h²), which contracts the error for sufficiently small nonzero h of either sign. Japanese page 144 uses the neutral convergence-condition wording. During the mandated second reading, amend the English to identify a sufficient condition and align the Japanese explicitly. No English change made during the Japanese phase.

## Koike Yūken chronology: PDF196 / PDF198
During Japanese chronology comparison, observed that corrected English prints Koike Yūken died aged71 under1707 (PDF196) and again under1754 (PDF198). Reinspect both native scan places during the required second reading and examine relevant internal mentions before deciding whether an internal-discrepancy note is needed; do not silently select a date or assume distinct/same identities. Both dates retained in Japanese.

## Japanese Temple terminology (PDF182,184,189,198,199)
General sangaku temples rendered 社寺 on199. Earlier named places were translated literally Gion寺 and Atago寺. At the required recurrence review check the named-site context and resolve the distinction consistently (consider whether 社 is the appropriate Japanese contextual rendering); retain Mikami’s romanized proper-name component and do not alter English.

## PDF200 celestial glove
Japanese200 now renders the printed celestial glove literally as 天の手袋 and includes an explicit note that glove (hand covering) appears to be a misprint for globe (celestial sphere). During the required native-scan second reading verify glove again and add the equivalent English note if warranted, so both readers carry the same editorial information. No English source edit was made during the Japanese phase.

- JA236 terminology: standardize reversion of series to 級数の反転. Earlier reviewed passages use 級数の逆転 (locator search found several); later passages already use 反転. During the required recurrence audit check all against their English/native contexts and log each change.

## PDF 276: strict derivative criterion versus boundary attraction

The English editorial note says local attraction requires x²<b. At the boundary a=2b^(3/2), scaling by sqrt(b) gives f(u)=2/(1+u²); f(f(u))-u=-(u-1)^3(u²+u+2)/((1+u²)^2+4), so the fixed point remains locally attracting. Amend English to make x²<b a sufficient strict-derivative condition and, if useful, state the boundary behavior. Japanese 276 already uses sufficient wording. Confirm and log in the required final correction review; do not mark the current note confirmed as written.

## PDF 277: additional recurring details

Include the Atago Temple in Yedo occurrence in the named-shrine terminology audit (existing Japanese Atago 寺). Also close the missing quotation mark after increase in the English editorial footnote during its final review; this is editorial punctuation, not an original reading.

PDF 278 also has a missing closing quotation mark after different signs in an English editorial note. Include it with PDF 277 in the editorial quotation-mark recurrence search.

PDF 279: the English editorial note also lacks the closing quotation mark after 0 3. Include with the PDF 277–278 editorial quotation-mark audit.

Editorial quotation audit must cover all English added notes, including PDF 284 (two unclosed quoted product strings), not only the first examples at PDF 277–279. Search and inspect every added note with an opening TeX quotation mark.

- Layout audit: original footnotes placed inside restored minipages must retain the book’s main footnote sequence, not default minipage letter labels. Inspect preamble and restore main-page note behavior during build, including PDF 321 and earlier figure paragraphs.
- Recurrence search: Japanese invented boundary ellipses (……), partial-word continuations and doubled predicates; several found in PDFs 297, 310 and 315–316. Search both sources after JA is complete.

- Recurrence audit: magic circle was established as 魔円 at PDF125/TERMS, but PDF304 and index353 used 魔円陣. Index353 corrected; reconcile PDF304 after native-crop second reading.

- PDF 343: change 日本数学略史 to 日本数学小史 and reconcile TERMS row 256 with row 25; recurrence search recorded in RECURRENCE_SEARCH.md during PDF 24 audit.

- Recurring untranslated English titles: Biographical Notices on JA39,40,51,59,60,77,78; Biographical Collections on61; T'ang Records on72,73 (75 corrected). Reconcile to 伝記略, 伝記集, and T'ang王朝の記録, after native-context checks. PDF47 and TERMS115 use 伝記集成 versus later 伝記集; settle and log one title convention. Search all source and correction occurrences.

- RESOLVED PDF83 interpolation: C2892–C2893 qualify the general formula; numerical example remains correct. Rechecked symbolic difference and all exact page083 computations.

Additional untranslated shortened title: Japanese PDF 0124 footnote still has Smith and Mikami, History; PDF 103 corrected by C2897. Include in recurring English-title search.

- Editorial numerical ellipses: independently recomputed values on PDF221 show rounded last digits before \ldots (314.162406962105 vs actual 314.162406962104889; 314.159265363995 vs actual 314.159265363994582). At the recurrence sweep replace with actual leading digits or explicitly rounded approximations in both languages and second-read the new rows. The PDF225 alpha1 analogue is being fixed during its audit.

- PDF 253: native prose A2,A3 continuation dots are raised; both sources currently use ldots. Inspect and amend during recurrence review. PDF 254 analogous two cases now corrected.

- Coefficient-stack recurrence: PDF 253 and 255 third coefficient column appears left-aligned rather than current r; review alongside rendered QA. PDF 256 first stack centered, second left, second vertical rule begins on row 2; now refined against detail.

- PDF 347 recurrence follow-up: check cross multiplication / 交差乗法 against established 交乗 and 斜乗 distinctions; no automatic replacement.

- PDF357: retain hanging qualifier in the restored suishi sagitta gloss: 矢高 should be refined to 垂れ下がる矢高 after recovery replay.

## Dispositions after the complete correction audit

| Candidate | Disposition and evidence record |
|---|---|
| PDF83 general interpolation | Qualified in C2892–C2893; the supplied numerical example remains correct. Exact and symbolic checks recorded. |
| PDF144 derivative condition | C2972–C2974 explicitly identify a sufficient condition. |
| Koike chronology, PDF196/198 | Both printed dates retained; internal-discrepancy notes C3084–C3085, quotation closed C3363. |
| Gion / Atago Temple | Retain literal Temple as 寺 with the original romanized name. Do not substitute a modern site identification without scan evidence. Index aligned in C3343. Generic sangaku contexts use 社寺. |
| PDF200 celestial glove | Original glove retained and explicitly explained in English C3089; corresponding Japanese note already present. |
| Series reversion | 級数の反転 throughout the relevant contexts, including C3001–C3004 subsequently refined by C3357–C3360, C3053 and the earlier PDF236 correction. |
| PDF276 boundary convergence | C3261 states the strict derivative condition as sufficient; boundary behavior checked algebraically. |
| Editorial quotation marks, PDF277–279/284 and elsewhere | C3262, C3263, C3266, C3270 and subsequent local fixes; balanced full-footnote recurrence search finds no unclosed editorial quotation. |
| Original footnote in a minipage | PDF321 repaired in C3394–C3395; global original/editorial separation in C3392–C3393 and C3408–C3409. Rendered inspection found one consumed English word space, repaired C3407. Final reread and rerender recorded separately. |
| Invented Japanese boundary ellipses and partial words | Full recurrence search completed. Five remaining Japanese double-ellipsis strings are accounted for individually in RECURRENCE_SEARCH.md; no invented page-boundary ellipsis retained. |
| Magic circle, PDF304 | 魔円 restored in C3379; index uses the same term. |
| Hayashi short history title | PDF343 and TERMS aligned in C3340–C3341, following the PDF12/24 convention. |
| Biographical and dynastic titles | C3345–C3356 reconcile the listed titles; residual Sui Records at PDF67 corrected and reread in C3406. |
| Smith and Mikami, History at PDF124 | Corrected consistently in C2933. |
| Editorial numerical ellipses, PDF221 | C3366–C3371 use actual leading digits; independent 80-digit and rational checks in verify_221.py. |
| PDF253 raised continuation dots | C3374 and C3376 confirmed against enlarged print. |
| PDF253/255 coefficient stacks | C3373–C3378 align the stacks and lower shared interval with native rules; both final readers passed the rendered inspection, including the adjacent PDF256 stacks. |
| PDF347 cross multiplication | Generic 交差乗法 retained; named 交乗 and 斜乗 remain distinct. Native347 and both-source recurrence results recorded. |
| PDF357 hanging sagitta | C3372 restores the qualifier as 垂れ下がる矢高. |
