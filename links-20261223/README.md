# Links in the readers (23 December 2026)

Mikami's own table of contents, the page numbers of his index, the references of the text to pages of this book, and the
page numbers in the editorial appendix are links to their pages in all four readers, and links are shown in a quiet blue
instead of being hidden. Nothing in the text changed: the text of every page of the four readers is the same as before
(compared page by page with the PDFs of commit `5a234b1`), and so is the number of pages.

How, by macro and program:
- `\scanpage` sets two link targets at the head of each page: `mikascan.NNNN` (the page of the scan) and, for a printed page,
  `mikapage.N`. Printed page N is scan page N+14 for all 347 printed pages (checked against every page heading); pages V to X
  are scans 0009 to 0014. `\mikaP{N}` prints N as a link to printed page N.
- `\tocline` (Mikami's contents, scan pages 0013 and 0014): the title and the page number lead to the page.
- [mikami_links_1223.py](mikami_links_1223.py) wraps the page numbers at the end of every index entry in `\mikaP`
  (1,655 entries, 4,139 numbers in each reader; ranges with a dash, "to" or から; a doubt mark or an editorial note among the
  numbers is skipped over), and the text's references to its own pages: "(see p. 201)" and "(given on p. 164)" in every
  reader, and the editorial notes' "printed page N", "printed p. N" and 印刷頁N in the readers with notes. What it wrapped
  is listed in [links_1223.json](links_1223.json).
- [make_appendix.py](../appendix-20261223/make_appendix.py) now writes every page of the print in the appendix as `\mikaP`
  (1,507 links: the pages of the glossary entries and every p.~ and pp.~ of Appendix A).

Checks: the four readers built with XeLaTeX, no errors and no missing characters; every link resolves, and each of the
5,768 page links of the English reader (4,250 in the Japanese) lands on the page whose heading names that printed page.

Done by Claude Opus 5.5 (Anthropic) at effort max, 23 December 2026. CC0 1.0.
