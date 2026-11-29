"""Index and render reader pages; visual verdicts must be entered by the reviewer."""
from pathlib import Path
import argparse, csv, hashlib, json, re, shutil, subprocess
import fitz
from PIL import Image, ImageDraw, ImageFont
import review

ROOT = review.ROOT
TMP = ROOT / '_review_tmp' / 'pdf_qa'
FIELDS = ['language', 'reader_page', 'scan_page', 'reasons', 'pdf_sha256',
          'date_utc', 'verdict', 'finding']
RISK_SCANS = {83, 89, 123, 144, 147, 148, 159, 161, 162, 163, 181,
              198, 199, 200, 207, 208, 209, 221, 227, 228, 229, 230, 231,
              236, 245, 246, 250, 252, 253, 254, 255, 256, 258, 259,
              268, 269, 276, 277, 278, 279, 284, 285, 286, 287, 288,
              289, 290, 291, 295, 296, 300, 301, 305, 306, 307, 309,
              321, 327, 330, 335, 343, 354, 357}


def index(lang):
    pdf = ROOT / 'pdf' / f'mikami1913_{lang}.pdf'
    doc = fitz.open(pdf)
    digest = hashlib.sha256(pdf.read_bytes()).hexdigest()
    toc = doc.get_toc()
    chapters = {n for level, title, n in toc if level == 2}
    source = (ROOT / 'sources' / f'mikami1913_{lang}.tex').read_text()
    vector_scans = set()
    panel_scans = set()
    for m in re.finditer(r'\\scanpage\{(\d+)\}', source):
        end = source.find(r'\scanpage{', m.end())
        part = source[m.end():end if end >= 0 else len(source)]
        if r'\begin{tikzpicture}' in part:
            vector_scans.add(int(m[1]))
        if r'\begin{minipage}' in part:
            panel_scans.add(int(m[1]))
    rows = []
    scan = 0
    for n, page in enumerate(doc, 1):
        text = page.get_text()
        match = re.search(r'PDF\s+(?:page\s+)?(\d{4})(?:\s*頁)?', text)
        if match:
            scan = int(match[1])
        reasons = []
        if n in chapters:
            reasons.append('chapter opening')
        if page.get_images(full=True):
            reasons.append('figure or glyph crop')
        if scan in vector_scans:
            reasons.append('vector layout')
        if scan in panel_scans:
            reasons.append('side-by-side layout')
        if 345 <= scan <= 361:
            reasons.append('index')
        if scan in RISK_SCANS:
            reasons.append('targeted layout')
        if n <= 3 or n > len(doc)-3 or (scan and scan % 15 == 0):
            reasons.append('distributed sample/front or end matter')
        rows.append({'language': lang, 'reader_page': n, 'scan_page': scan,
                     'reasons': '; '.join(reasons), 'pdf_sha256': digest,
                     'date_utc': '', 'verdict': '', 'finding': ''})
    TMP.mkdir(parents=True, exist_ok=True)
    target = ROOT / f'PDF_PAGES_{lang}.tsv'
    with target.open('w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=FIELDS, delimiter='\t', lineterminator='\n')
        w.writeheader(); w.writerows(rows)
    (ROOT / f'PDF_OUTLINE_{lang}.json').write_text(json.dumps(toc, ensure_ascii=False, indent=2))
    print(json.dumps({'language': lang, 'pages': len(doc), 'selected': sum(bool(r['reasons']) for r in rows),
                      'chapters': len(chapters), 'figure_pages': sum('figure' in r['reasons'] for r in rows),
                      'index_pages': sum('index' in r['reasons'] for r in rows),
                      'vector_scans': sorted(vector_scans)}, ensure_ascii=False))


def page_rows(lang):
    with (ROOT / f'PDF_PAGES_{lang}.tsv').open() as f:
        return list(csv.DictReader(f, delimiter='\t'))


def extend_panel_selection(lang):
    """Add all source minipage pages without discarding existing visual verdicts."""
    source = (ROOT / 'sources' / f'mikami1913_{lang}.tex').read_text()
    panels = set()
    for m in re.finditer(r'\\scanpage\{(\d+)\}', source):
        end = source.find(r'\scanpage{', m.end())
        part = source[m.end():end if end >= 0 else len(source)]
        if r'\begin{minipage}' in part:
            panels.add(int(m[1]))
    rows = page_rows(lang)
    added = []
    for row in rows:
        if int(row['scan_page']) in panels and 'side-by-side layout' not in row['reasons']:
            if not row['reasons']:
                added.append(int(row['reader_page']))
            row['reasons'] = '; '.join(filter(None, [row['reasons'], 'side-by-side layout']))
    with (ROOT / f'PDF_PAGES_{lang}.tsv').open('w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=FIELDS, delimiter='\t', lineterminator='\n')
        w.writeheader(); w.writerows(rows)
    print(json.dumps({'language': lang, 'newly_selected_reader_pages': added,
                      'panel_scan_pages': sorted(panels)}))


def render(lang, pages, dpi=110):
    dest = TMP / lang
    dest.mkdir(parents=True, exist_ok=True)
    pdf = ROOT / 'pdf' / f'mikami1913_{lang}.pdf'
    for n in pages:
        prefix = dest / f'p{n:03}'
        if not prefix.with_suffix('.png').exists():
            subprocess.run(['pdftoppm', '-f', str(n), '-l', str(n), '-r', str(dpi),
                            '-singlefile', '-png', str(pdf), str(prefix)], check=True,
                           stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
    return dest


def contact(lang, pages, name=None):
    assert 1 <= len(pages) <= 2
    dest = render(lang, pages)
    rows = {int(r['reader_page']): r for r in page_rows(lang)}
    pictures = [Image.open(dest / f'p{n:03}.png').convert('RGB') for n in pages]
    gap, header = 16, 35
    out = Image.new('RGB', (sum(p.width for p in pictures) + gap*(len(pages)-1),
                            max(p.height for p in pictures)+header), '#e4e4e4')
    draw = ImageDraw.Draw(out)
    font = ImageFont.truetype('DejaVuSans.ttf', 18)
    x = 0
    for n, p in zip(pages, pictures):
        label = f'{lang.upper()} | reader page {n} | scan {rows[n]["scan_page"]}'
        draw.text((x+12, 8), label, font=font, fill='black')
        out.paste(p, (x, header)); x += p.width+gap
    target = TMP / (name or f'{lang}_{"_".join(str(n) for n in pages)}.png')
    out.save(target)
    print(str(target))


def mark(lang, pages, finding, verdict='pass'):
    rows = page_rows(lang)
    for row in rows:
        if int(row['reader_page']) in pages:
            assert not row['date_utc'], ('already marked', lang, row['reader_page'])
            row['date_utc'] = review.now()
            row['verdict'] = verdict
            row['finding'] = finding
    with (ROOT / f'PDF_PAGES_{lang}.tsv').open('w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=FIELDS, delimiter='\t', lineterminator='\n')
        w.writeheader(); w.writerows(rows)
    with (ROOT / 'progress.log').open('a') as f:
        f.write(f'pdf {lang} reader {",".join(map(str,pages))} {verdict} {review.now()}\n')
    print(json.dumps({'language':lang,'reader_pages':pages,'verdict':verdict}))


def refresh(lang):
    """Retain a visual verdict only if the rebuilt page has identical rendered pixels."""
    old = page_rows(lang)
    old_digest = old[0]['pdf_sha256']
    history = ROOT / 'pdf_review_history'
    history.mkdir(exist_ok=True)
    shutil.copyfile(ROOT / f'PDF_PAGES_{lang}.tsv', history / f'{lang}_{old_digest[:12]}.tsv')
    old_dir = TMP / f'{lang}_{old_digest[:12]}'
    current_dir = TMP / lang
    if current_dir.exists():
        if old_dir.exists():
            shutil.rmtree(old_dir)
        current_dir.rename(old_dir)
    index(lang)
    new = page_rows(lang)
    new_by_page = {int(r['reader_page']): r for r in new}
    events = []
    for previous in old:
        if not previous['date_utc']:
            continue
        n = int(previous['reader_page'])
        current = new_by_page.get(n)
        if not current:
            continue
        render(lang, [n])
        before = Image.open(old_dir / f'p{n:03}.png').convert('RGB')
        after = Image.open(TMP / lang / f'p{n:03}.png').convert('RGB')
        identical = before.size == after.size and before.tobytes() == after.tobytes()
        if identical and previous['verdict'] == 'pass':
            for key in ['date_utc', 'verdict', 'finding']:
                current[key] = previous[key]
        events.append(dict(language=lang, reader_page=n, scan_page=current['scan_page'],
                           previous_pdf_sha256=old_digest, new_pdf_sha256=current['pdf_sha256'],
                           identical_pixels=str(identical), date_utc=review.now(),
                           result='visual verdict retained' if identical and previous['verdict']=='pass'
                                  else 'fresh visual inspection required'))
    with (ROOT / f'PDF_PAGES_{lang}.tsv').open('w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=FIELDS, delimiter='\t', lineterminator='\n')
        w.writeheader(); w.writerows(new)
    if events:
        review.append_tsv('PDF_BUILD_REFRESH.tsv', list(events[0]), events)
    print(json.dumps(events, ensure_ascii=False))


def next_contact(lang):
    pending = [r for r in page_rows(lang) if r['reasons'] and not r['date_utc']]
    chosen = pending[:2]
    if not chosen:
        print('No unreviewed selected pages remain.')
        return
    print(json.dumps([{k:r[k] for k in ['reader_page','scan_page','reasons']} for r in chosen]))
    contact(lang, [int(r['reader_page']) for r in chosen], f'{lang}_next.png')


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('action', choices=['index', 'contact', 'render', 'refresh', 'next'])
    parser.add_argument('language', choices=['en', 'ja'])
    parser.add_argument('pages', nargs='*', type=int)
    args = parser.parse_args()
    if args.action == 'index': index(args.language)
    elif args.action == 'refresh': refresh(args.language)
    elif args.action == 'next': next_contact(args.language)
    elif args.action == 'contact': contact(args.language, args.pages)
    else: render(args.language, args.pages)
