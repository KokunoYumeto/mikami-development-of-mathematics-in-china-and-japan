"""Search both editions for every repeated literal edit fragment and named family.

This is a locator audit, not an inference that every surviving old fragment is
wrong. Physical variants and mathematical contexts are adjudicated in the page
and second-reading records.
"""
import collections, csv, difflib, json, re
import review


def pages(text):
    starts = list(re.finditer(r'\\scanpage\{(\d+)\}', text))
    return [(int(m[1]), text[m.start():starts[i+1].start() if i+1 < len(starts) else len(text)])
            for i, m in enumerate(starts)]


def hits(parts, pattern, literal=True):
    found = []
    for page, body in parts:
        n = body.count(pattern) if literal else len(re.findall(pattern, body))
        if n:
            found.append(f'{page}:{n}')
    return '; '.join(found)


def main():
    texts = {lang: (review.ROOT / f'sources/mikami1913_{lang}.tex').read_text() for lang in ('en', 'ja')}
    parts = {lang: pages(text) for lang, text in texts.items()}
    groups = collections.defaultdict(set)
    for i, row in enumerate(review.read_tsv('CORRECTIONS.tsv'), 1):
        # Exclude purely global preamble changes from the lexical audit.
        if row['pdf_page'] == '0':
            continue
        matcher = difflib.SequenceMatcher(None, row['old'], row['new'], autojunk=False)
        for tag, a, b, c, d in matcher.get_opcodes():
            if tag == 'equal':
                continue
            old, new = row['old'][a:b].strip(), row['new'][c:d].strip()
            if old != new and max(len(old), len(new)) <= 200:
                groups[(old, new)].add(i)
    fields = ['family', 'correction_rows', 'old_fragment', 'new_fragment',
              'en_old_page_counts', 'ja_old_page_counts', 'en_new_page_counts', 'ja_new_page_counts']
    out = []
    for old, new in sorted(groups):
        ids = groups[(old, new)]
        if len(ids) < 2:
            continue
        r = dict(family=f'R{len(out)+1:04}', correction_rows=', '.join(f'C{i:04}' for i in sorted(ids)),
                 old_fragment=old, new_fragment=new)
        for lang in ('en', 'ja'):
            r[f'{lang}_old_page_counts'] = hits(parts[lang], old) if old else '(insertion; no old fragment)'
            r[f'{lang}_new_page_counts'] = hits(parts[lang], new) if new else '(deletion; no new fragment)'
        out.append(r)
    path = review.ROOT / 'RECURRENCE_FRAGMENTS.tsv'
    with path.open('w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=fields, delimiter='\t', lineterminator='\n')
        w.writeheader(); w.writerows(out)
    families = [
        ('Romanization marks', r'[āēīōūĀĒĪŌŪăĕĭŏŭĂĔĬŎŬâêîôûÂÊÎÔÛäëïöüÄËÏÖÜàèìòù]'),
        ('Ditto typography', r',,|„|“'),
        ('Math multiplication and decimal dots', r'\\(?:cdot|dd)\b|\\mathpunct\{\\cdot\}|\d[.,]\\?,?\d'),
        ('Continuation dots', r'\\(?:ldots|cdots|dots)\b|……'),
        ('Radicals', r'\\sqrt(?:\[[^]]*\])?'),
        ('Prime encodings', r'\\prime\b|\^\{\\prime\}|[A-Za-z]'+"'{1,3}"),
        ('Printed date dashes', r'\d(?:--|---)\d'),
        ('Source note placement', r'\\footnote(?:mark|text)?(?:\[[^]]*\])?'),
        ('Figure and table placement', r'\\begin\{(?:minipage|array|tabular|aligned)\}'),
        ('Hayashi short history', r'Brief History|日本数学小史|日本数学略史'),
        ('Biographical works', r'Biographical (?:Notices|Collections)|伝記略|伝記集成|伝記集'),
        ('Dynastic records', r"T'ang Records|T'ang ?王朝の記録"),
        ('Geographical partial replacements', r'インド[ns]|ヨーロッパ[ns]|Japan|China|European|Arabian|Occidental|Korea'),
        ('Series reversion', r'reversion|級数(?:の)?(?:反転|逆転)'),
        ('Circle geometry', r'sagitta|矢高|弧長|円弓形|楕円弓形|円分|弧部分'),
        ('Magic circles', r'magic circles?|魔円陣|魔円'),
        ('Coefficients and roots', r'numerical coefficients?|数値係数|数係数|定数項|未定係数|開方|開平|開立'),
        ('Manuscripts and copies', r'manuscript|MS\.|稿本|写本|著者不明|無名写本'),
        ('Named multiplication procedures', r'cross.multiplication|ijō|shajō|交差乗法|交乗|斜乗'),
        ('Named temples', r'Gion|Atago|Sugawara|Shintō|神社|社寺'),
        ('Historical numerical terms', r'定母|帰数|還用数|定用数|演母|演数|原数'),
        ('Wasan geometrical terms', r'斜曲面|捩れ|懸垂線|吊り下げ糸|円楔|楕円楔|楔形立体|楕円描画器'),
        ('Institutional and bibliographical terms', r'幕府|天文局|天文官|天文台|東京数学物理学会記事|数学協会雑誌|数学史'),
        ('Japanese punctuation boundaries', r'[。\u3040-\u30ff\u4e00-\u9fff]\\footnote|。 ?。|、 ?、|……'),
        ('Editor notes and retained misprints', r'Editorial note|編者注|編集注|\\unclear\{|\\uncertain\{'),
        ('Bare footnote mark before Latin text', r'\\footnotemark[ \t\r\n]+[A-Za-z]'),
        ('Panel paragraph and top anchors', r'\\par\\noindent\\begin\{minipage\}|\\begin\{minipage\}\[t\]\{[^}]+\}\\vspace\{0pt\}'),
    ]
    results = []
    for name, pattern in families:
        results.append({'family': name, 'regex': pattern,
                        'en_page_counts': hits(parts['en'], pattern, False),
                        'ja_page_counts': hits(parts['ja'], pattern, False)})
    with (review.ROOT / 'RECURRENCE_FAMILIES.tsv').open('w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=['family','regex','en_page_counts','ja_page_counts'], delimiter='\t', lineterminator='\n')
        w.writeheader();w.writerows(results)
    print(json.dumps({'time_utc': review.now(), 'repeated_literal_fragments': len(out), 'named_families': len(results)}))


if __name__ == '__main__':
    main()
