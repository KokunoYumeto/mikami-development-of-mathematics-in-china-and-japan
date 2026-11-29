## Recurring signs, romanizations, glyph macros and abbreviations

| Printed feature / convention | Source representation | Review rule |
|---|---|---|
| Source-page boundary | `\scanpage{NNNN}{description}` | NNNN = JP2 suffix + 1; physical scan page, not reader PDF pagination. |
| Long Japanese vowels | `ō`, `ū`; occasional other accents | Keep each occurrence as printed, including inconsistent romanization. |
| Chinese romanization | apostrophes, hyphens, `ü` and other diacritics | Compare each occurrence with enlarged ink; no conversion to pinyin. |
| Italic titles and words | `\emph{...}`, occasionally `\textit{...}` | Compare emphasis and punctuation boundaries. |
| Small capitals | `\textsc{...}` where present | Preserve the print's distinction from full capitals. |
| Footnotes | `\footnote{...}`; original numeric counter reset in `\scanpage` | Compare mark, ordering and all note text. Added inline editorial notes use a separate E counter; standalone editorial notes follow their displays as small paragraphs. |
| Editorial uncertainty | `\unclear{...}`, `\uncertain{...}` | Resolve only from ink; never treat the old label as evidence. |
| Counting rods / sangi | `\rodglyph{height}{filename}` | Compare orientation, number of strokes and complete image extent. |
| Figures and large rod tables | `\includegraphics` and shared `img/` | Check the actual crop against the page, labels, captions and position. |
| Fractions / powers / indices | `\frac`, superscript `^`, subscript `_` | Check every sign and recompute explicit numerical examples. |
| Currency / length / weight names | Roman or italic source words | Preserve historical spelling and units; do not silently standardize. |
| Page references / dates | `p.`, `pp.`, `B. C.`, `A. D.` etc. | Compare digits, abbreviation, punctuation and cross-reference target. |
| Chinese breve versus umlaut | `ŭ` / `ü`, including Sun-Tsŭ and Szŭ-ma | Breves checked in enlarged ink; do not normalize distinct marks. |
| Chinese circumflex | `ê`, as in Ch’êng, Ch’ên and Ch’un-fêng | Preserve each printed accent. |
| Repeated-entry sign | `„` | Fang-ch’êng tables use a low double mark, not an opening high quotation mark. |
| Decimal point | `·` in prose; tightly set `\cdot` in mathematics where needed | Compare point height with ink. Raised decimal points are not multiplication signs; repeated-error audit must include earlier decimal tokens. |
| Difference / plus-or-minus | `\sim`, `\pm` | Preserve the specific printed operator; do not infer it from the intended equation. |
| Footnote mark form | `\arabic{footnote})` | The early pages print a superscript numeral followed by a closing parenthesis. |
| Same-facing quotation marks | Literal `“...“` where required | Preserve occurrence-specific print instead of globally regularizing quotation direction. |
| Positional root tables | Supplied table image assets | Numerals and blank columns jointly define the value; check every cell and the prose separately. |
| Negative rod numeral | Diagonal stroke in retained image assets | Compare the entire diagonal and the nonzero digit it crosses; trailing zero circles can remain to its right. |
| Zero circle | `\bigcirc`, or a circle within a rod asset | Enlarge each occurrence; incidental irregular ink specks are not automatically a mathematical centre dot. Retained scan assets preserve all such ink. |

- Raised zero as degree mark: PDF156 prints 45^0 with a narrow oval zero; source 45^0 preserves that glyph. It is distinct from a rounded degree ring; recurring angle forms were checked individually.

- Baseline multiplication points: PDF157 prints (2.3), (4.5), (6.7) and baseline points between odd-square factors. These differ typographically from middle decimal dots; the recurrence search and second reading preserve the occurrence-specific product glyphs.

- Fractional decimal tails (PDF 218): $0·666\frac{2}{3}$ means $(666+2/3)/1000$, and $0·523\frac{203}{339}$ means $(523+203/339)/1000$. Preserve the printed notation; the fraction belongs to the last displayed decimal place.

- Summation notation (PDF 261–262): PDF 261 and the upper formulas on PDF 262 use ordinary capital Sigma, encoded as `\Sigma`. The lower fractional-weight proof on PDF 262 uses large summation signs, retained as `\sum`. The defined range is r=2 through n; compare each occurrence and its printed size.

The plus-over-wavy-difference sign on PDF245 is preserved as `\mathbin{\underset{\sim}{+}}`; it is distinct from a simple plus and from the straight-stroke `\pm`.
The reversed wavy pair on PDF246 is `\mathbin{\overset{\sim}{+}}`; straight-stroke signs on the same page remain `\pm` and `\mp`.
