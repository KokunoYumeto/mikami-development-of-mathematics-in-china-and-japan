"""Check the delivered records and editions against the original supplied ZIP.

Usage: python3 scripts/final_audit.py --original INPUT.zip --write
Optional: --package OUTPUT.zip verifies an already-created delivery archive.
The input pathname is deliberately never serialized into a report.
This audit verifies artifacts and records, not the truth of a visual judgment.
"""
from pathlib import Path
import argparse
import collections
import csv
import hashlib
import io
import json
import re
import zipfile

import fitz
from PIL import Image

import review
import second_read
from package_review import EXCLUDED

ROOT = review.ROOT
KINDS = {'reading', 'character', 'formula', 'table', 'figure', 'translation',
         'misprint of the original noted', 'typesetting', 'structure'}
EVENT_TYPES = {'targeted proof check', 'independent re-proof',
               'computation or formal certificate', 'used and rechecked in this run',
               'carried as background without fault found',
               "refuted, with the refined statement's id"}


def sha(data):
    return hashlib.sha256(data).hexdigest()


def object_sha(obj):
    return sha(json.dumps(obj, sort_keys=True, ensure_ascii=False).encode())


def text_bytes(data):
    return data.decode('utf-8').replace('\r\n', '\n').replace('\r', '\n')


def deliverables():
    return sorted(p for p in ROOT.rglob('*') if p.is_file()
                  and not any(part in EXCLUDED for part in p.relative_to(ROOT).parts)
                  and p.suffix not in {'.zip', '.pyc'})


def original_section(text, page):
    match = re.search(r'\\scanpage\{' + f'{page:04}' + r'\}', text)
    assert match, ('missing original section', page)
    end = text.find(r'\scanpage{', match.end())
    return text[match.start():end if end >= 0 else len(text)]


def replay(initial, rows, filename):
    text = initial
    count = 0
    for number, row in enumerate(rows, 1):
        if row['file'] != filename:
            continue
        assert row['old'], ('empty old fragment', number)
        positions = [m.start() for m in re.finditer(re.escape(row['old']), text)]
        matches = [pos for pos in positions
                   if str(text.count('\n', 0, pos) + 1) == row['line']]
        assert len(matches) == 1, ('correction replay ambiguity', number, row['line'])
        start = matches[0]
        text = text[:start] + row['new'] + text[start + len(row['old']):]
        count += 1
    return text, count


def privacy_findings(files):
    # Build directory prefixes from components so this scanner does not match itself.
    roots = ['workspace', 'home', 'Users', 'tmp', 'var', 'mnt', 'root', 'opt', 'usr', 'etc']
    prefixes = ['/' + root + '/' for root in roots]
    email = re.compile(r'[A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,}')
    drive = re.compile(r'\b[A-Za-z]:[\\/](?:Users|Temp|workspace)[\\/]')
    findings = []
    text_count = pdf_count = image_count = 0
    for path in files:
        relative = path.relative_to(ROOT).as_posix()
        if path.suffix == '.pdf':
            with fitz.open(path) as doc:
                content = '\n'.join(page.get_text() for page in doc)
                content += json.dumps(doc.metadata, ensure_ascii=False)
                content += json.dumps(doc.get_toc(), ensure_ascii=False)
                # Inspect object dictionaries too, where producer paths can hide.
                content += '\n'.join(doc.xref_object(x, compressed=False)
                                     for x in range(1, doc.xref_length()))
            pdf_count += 1
        elif path.suffix.lower() in {'.png', '.jpg', '.jpeg'}:
            with Image.open(path) as im:
                content = repr(im.info)
                im.verify()
            image_count += 1
        else:
            try:
                content = path.read_text(encoding='utf-8')
            except UnicodeDecodeError:
                findings.append({'file': relative, 'issue': 'unclassified binary'})
                continue
            text_count += 1
        if any(prefix in content for prefix in prefixes) or drive.search(content):
            findings.append({'file': relative, 'issue': 'absolute local pathname'})
        if email.search(content):
            findings.append({'file': relative, 'issue': 'email address'})
    return {'text_files': text_count, 'pdf_files': pdf_count,
            'image_metadata_files': image_count, 'findings': findings}


def audit(original):
    result = {'time_utc': review.now(), 'reviewer': review.WHO,
              'scope': 'Artifact and record consistency; visual verdicts remain the reviewer’s recorded judgments.'}
    changes = review.read_tsv('CORRECTIONS.tsv')
    audits = review.read_tsv('SECOND_READ.tsv')
    events = review.read_tsv('CHECK_EVENTS.tsv')
    figures = review.read_tsv('FIGURES.tsv')
    pages = [json.loads(line) for line in (ROOT / 'review_records.jsonl').read_text().splitlines()
             if line.strip()]
    expected = [(lang, page) for lang in ('en', 'ja') for page in range(1, 367)]
    assert [(r['language'], r['page']) for r in pages] == expected
    progress = (ROOT / 'progress.log').read_text()
    committed = [(m[1], int(m[2])) for m in re.finditer(r'^(en|ja) (\d+) done ', progress, re.M)]
    assert committed == expected
    check_record = (ROOT / 'CHECK_RECORD.md').read_text()
    for lang, page in expected:
        assert f'## {lang.upper()} — PDF page {page:03}' in check_record
    assert all(r['notes'] and r['time'] for r in pages)
    assert pages[365]['time'] < pages[366]['time']
    result['page_reviews'] = {'en': 366, 'ja': 366, 'ordered_commits': len(committed),
                              'start_utc': progress.splitlines()[0],
                              'english_completed_utc': pages[365]['time'],
                              'japanese_completed_utc': pages[-1]['time']}

    assert changes and all(set(row) == set(review.FIELDS) for row in changes)
    assert {r['kind'] for r in changes} <= KINDS
    assert all(r['reason'] and r['evidence'] and r['old'] != r['new'] for r in changes)
    assert all(r['language'] in {'en', 'ja', 'build'} for r in changes)
    assert all(r['pdf_page'].isdigit() and 0 <= int(r['pdf_page']) <= 366 for r in changes)
    by_row = {int(r['row']): r for r in audits}
    assert len(by_row) == len(audits) == len(changes)
    assert set(by_row) == set(range(1, len(changes) + 1))
    for number, row in enumerate(changes, 1):
        item = by_row[number]
        assert item['row_sha256'] == second_read.digest(row), ('second reading digest', number)
        assert item['confidence'] in {'high', 'medium', 'low'}
        assert item['status'] in {'confirmed', 'amended', 'withdrawn'}
        assert row['confidence'] == (item['confidence'] + '; ' + item['status']
                                     + '; second reading ' + item['date_utc'])
        assert item['language'] == row['language'] and item['pdf_page'] == row['pdf_page']
        assert item['scan_region'] and item['finding']
    migrations = review.read_tsv('METADATA_NORMALIZATION.tsv')
    for item in migrations:
        number = int(item['row'])
        row = changes[number - 1]
        old = dict(row, kind=item['old_kind'])
        assert row['kind'] == item['new_kind']
        assert second_read.digest(old) == item['previous_row_sha256']
        assert second_read.digest(row) == item['current_row_sha256']
        assert by_row[number]['date_utc'] == item['second_read_date_utc']
    result['corrections'] = {'total': len(changes),
        'by_language': dict(collections.Counter(r['language'] for r in changes)),
        'by_kind': dict(sorted(collections.Counter(r['kind'] for r in changes).items())),
        'second_read_status': dict(collections.Counter(r['status'] for r in audits)),
        'confidence': dict(collections.Counter(r['confidence'] for r in audits)),
        'current_row_digests_verified': len(audits),
        'category_digest_migrations_verified': len(migrations)}

    assert len({e['id'] for e in events}) == len(events)
    assert all(e['who'] == review.WHO and e['how'] in EVENT_TYPES
               and e['result'] and e['where'] and e['date_utc'] for e in events)
    for item in review.read_tsv('EVENT_METADATA_NORMALIZATION.tsv'):
        row = events[int(item['row']) - 1]
        assert row['id'] == item['event_id']
        assert row['how'] == item['new_how'] and row['result'] == item['new_result']
        assert object_sha(row) == item['current_sha256']
        old = dict(row, how=item['old_how'], result=item['old_result'])
        assert object_sha(old) == item['previous_sha256']
        assert row['date_utc'] == item['original_event_date_utc']
    mathematical_pages = {int(r['pdf_page']) for r in changes
                          if r['kind'] in {'formula', 'table', 'misprint of the original noted'}
                          and int(r['pdf_page']) > 0}
    event_pages = set()
    for row in events:
        match = re.search(r'PDF\s*(\d+)', row['where'])
        if match:
            event_pages.add(int(match[1]))
    assert mathematical_pages <= event_pages
    result['check_events'] = {'total': len(events), 'unique_ids': len(events),
        'by_type': dict(collections.Counter(e['how'] for e in events)),
        'mathematical_correction_pages_with_event_records': len(mathematical_pages),
        'event_metadata_migrations_verified': len(review.read_tsv('EVENT_METADATA_NORMALIZATION.tsv'))}

    assert len({f['file'] for f in figures}) == len(figures)
    assets = {p.name for p in (ROOT / 'sources' / 'img').iterdir() if p.is_file()}
    assert assets == {f['file'] for f in figures}
    assert all(f['verdict'] in {'kept', 'recropped', 'replaced'} and f['what'] and f['reason']
               for f in figures)
    image_rows = {r['file'] for r in changes if r['file'].startswith('sources/img/')}
    result['source_replay'] = {}
    result['unchanged_notices'] = {}
    with zipfile.ZipFile(original) as archive:
        manifest = list(csv.DictReader(io.StringIO(archive.read('MANIFEST.tsv').decode()), delimiter='\t'))
        for row in manifest:
            data = archive.read(row['path'])
            assert len(data) == int(row['bytes']) and sha(data) == row['sha256'], row['path']
        actual = {n for n in archive.namelist() if not n.endswith('/') and n != 'MANIFEST.tsv'}
        assert actual == {row['path'] for row in manifest}
        prior = json.loads((ROOT / 'manifest_verification.json').read_text())
        assert sha(original.read_bytes()) == prior['archive_sha256']
        result['original_archive'] = {'sha256': prior['archive_sha256'],
                                     'manifest_entries_reverified': len(manifest)}
        original_assets = {Path(n).name for n in actual if n.startswith('sources/img/')}
        assert original_assets <= assets
        changed_assets = []
        new_assets = []
        for name in sorted(assets):
            relative = 'sources/img/' + name
            if name not in original_assets:
                new_assets.append(name)
                assert relative in image_rows
            elif archive.read(relative) != (ROOT / relative).read_bytes():
                changed_assets.append(name)
                assert relative in image_rows
            else:
                assert next(f for f in figures if f['file'] == name)['verdict'] == 'kept'
        assert image_rows == {'sources/img/' + n for n in changed_assets + new_assets}
        result['figures'] = {'total': len(figures), 'original_names_retained': len(original_assets),
            'by_verdict': dict(collections.Counter(f['verdict'] for f in figures)),
            'changed_original_assets': len(changed_assets), 'new_assets': new_assets}
        for lang in ('en', 'ja'):
            relative = f'sources/mikami1913_{lang}.tex'
            before = text_bytes(archive.read(relative))
            current = (ROOT / relative).read_text()
            reproduced, count = replay(before, changes, relative)
            assert reproduced == current, ('source replay', lang)
            result['source_replay'][lang] = {'changes_replayed': count,
                'recorded_line_numbers_verified': count,
                'exact_text_match_after_input_newline_normalization': True,
                'source_sha256': sha((ROOT / relative).read_bytes())}
            labels_before = re.findall(r'\\label\{([^}]+)\}', before)
            labels_after = re.findall(r'\\label\{([^}]+)\}', current)
            assert all(label in labels_after for label in labels_before)
            definitions = r'\\(?:newcommand|renewcommand|providecommand)\*?\{(\\[A-Za-z@]+)\}'
            assert set(re.findall(definitions, before)) <= set(re.findall(definitions, current))
            image_references = re.findall(r'\{([^{}]+\.(?:png|jpg|jpeg))\}', current)
            assert {Path(name).name for name in image_references} == assets
            assert all(Path(name).parent.as_posix() in {'.', 'img'} for name in image_references)
            result['source_replay'][lang]['all_original_macro_names_retained'] = True
            result['source_replay'][lang]['original_literal_labels_retained'] = len(labels_before)
            result['source_replay'][lang]['required_assets_referenced'] = len(assets)
            title = r'\\begin\{titlepage\}.*?\\end\{titlepage\}'
            assert re.search(title, before, re.S).group() == re.search(title, current, re.S).group()
            tail = r'\section*{Edition notes}' if lang == 'en' else r'\section*{編集注}'
            assert before[before.index(tail):] == current[current.index(tail):]
            assert original_section(before, 6) == original_section(current, 6)
            markers = list(map(int, re.findall(r'\\scanpage\{(\d+)\}', current)))
            assert markers == [n for n in range(1, 367) if n not in {4, 8}]
            result['unchanged_notices'][lang] = {
                'titlepage': True, 'original_copyright_page': True, 'edition_notes_and_rights': True,
                'comparison': 'exact text after input newline normalization',
                'scan_markers': len(markers), 'blank_scans_without_markers': [4, 8]}
        unchanged = []
        for path in deliverables():
            relative = path.relative_to(ROOT).as_posix()
            if relative in actual and path.read_bytes() == archive.read(relative):
                assert relative.startswith('sources/img/'), ('unchanged supplied file', relative)
                unchanged.append(relative)
        result['unchanged_supplied_files'] = {'count': len(unchanged),
            'scope': 'Required edition figures only, under decision D001.'}

    result['pdfs'] = {}
    for lang in ('en', 'ja'):
        builds = sorted((ROOT / 'build_logs').glob(lang + '_*.json'))
        latest = json.loads(builds[-1].read_text())
        previous = json.loads(builds[-2].read_text())
        assert latest['exit_code'] == 0 and latest['references_equal_previous_pass']
        assert latest['reference_sha256'] == previous['reference_sha256']
        assert latest['source_sha256'] == result['source_replay'][lang]['source_sha256']
        assert latest['over_2pt'] == latest['over_10pt'] == 0
        assert not latest['missing_characters']
        assert not any(re.search(r'undefined|Rerun|may have changed', w, re.I)
                       for w in latest['warnings'])
        pdf = ROOT / 'pdf' / f'mikami1913_{lang}.pdf'
        pdf_digest = sha(pdf.read_bytes())
        ledger = review.read_tsv(f'PDF_PAGES_{lang}.tsv')
        with fitz.open(pdf) as doc:
            assert len(doc) == len(ledger)
            outline = doc.get_toc()
            assert outline == json.loads((ROOT / f'PDF_OUTLINE_{lang}.json').read_text())
            chapters = {n for level, _, n in outline if level == 2}
            assert len(chapters) == 47 and len(outline) == 50
            assert [int(r['reader_page']) for r in ledger] == list(range(1, len(doc) + 1))
            assert all(r['pdf_sha256'] == pdf_digest for r in ledger)
            for n, page in enumerate(doc, 1):
                row = ledger[n - 1]
                if n in chapters or page.get_images(full=True) or 345 <= int(row['scan_page']) <= 361:
                    assert row['reasons'], ('required rendered coverage', lang, n)
            selected = [r for r in ledger if r['reasons']]
            assert all(r['verdict'] == 'pass' and r['date_utc'] and r['finding'] for r in selected)
            result['pdfs'][lang] = {'reader_pages': len(doc), 'pdf_sha256': pdf_digest,
                'final_build': builds[-1].relative_to(ROOT).as_posix(),
                'source_sha256': latest['source_sha256'], 'stable_references': True,
                'overfull_count': latest['overfull_count'],
                'maximum_overfull_pt': max((x['pt'] for x in latest['overfull']), default=0),
                'over_2pt': 0, 'over_10pt': 0, 'missing_glyphs': 0,
                'selected_visual_passes': len(selected), 'chapter_openings': len(chapters),
                'image_pages': sum('figure or glyph crop' in r['reasons'] for r in selected),
                'index_pages': sum('index' in r['reasons'].split('; ') for r in selected),
                'outline_entries': len(outline)}

    files = deliverables()
    parsed = 0
    for path in files:
        if path.suffix == '.json':
            json.loads(path.read_text()); parsed += 1
        elif path.suffix == '.jsonl':
            for line in path.read_text().splitlines():
                if line.strip(): json.loads(line)
            parsed += 1
    result['structured_files_parsed'] = parsed
    result['privacy'] = privacy_findings(files)
    assert not result['privacy']['findings'], result['privacy']['findings']
    result['recurrence'] = {'repeated_literal_fragments': len(review.read_tsv('RECURRENCE_FRAGMENTS.tsv')),
                            'named_families': len(review.read_tsv('RECURRENCE_FAMILIES.tsv'))}
    result['status'] = 'PASS'
    return result


def write_reports(result):
    (ROOT / 'FINAL_AUDIT.json').write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n')
    c = result['corrections']
    lines = ['# Final artifact audit', '', f"Status: **{result['status']}**. {result['time_utc']}.", '',
        'This is a consistency audit of the delivered artifacts and their records. It does not replace '
        'the native-scan readings, mathematical checks or visual judgments documented separately.', '',
        '## Verified gates', '',
        f"- Reverified all {result['original_archive']['manifest_entries_reverified']} original manifest entries.",
        '- Verified 366 ordered English page records followed by 366 ordered Japanese records, '
        'with matching progress entries and CHECK_RECORD sections.',
        f"- Verified all {c['total']} correction records, their evidence, individual second readings and current row digests.",
        f"- Verified {c['category_digest_migrations_verified']} correction-category migrations and "
        f"{result['check_events']['event_metadata_migrations_verified']} event-category migrations against both retained hashes.",
        '- Replayed every TeX correction at its recorded line number from the supplied originals; '
        'the resulting text matches both delivered sources exactly after normalizing the original line endings.',
        '- Compared the complete title pages, original copyright pages, and closing edition/rights '
        'notices with the supplied sources: exact text preserved.',
        '- Verified all 110 original asset names and all three new assets; every changed or new '
        'asset has a correction record, and every asset has a figure verdict.',
        '- Verified the latest source hashes, stable cross-reference hashes, PDF outlines, complete '
        'required visual-coverage ledgers, and absence of overflows above 2 pt or missing glyphs.',
        '- Parsed all delivered JSON/JSONL files and checked delivered text, PDF text/dictionaries '
        'and image metadata for absolute local paths and email addresses.', '',
        '## Final readers', '',
        '| Reader | Pages | Selected visual passes | Chapters | Image pages | Index pages | Maximum overfull |',
        '|---|---:|---:|---:|---:|---:|---:|']
    for lang, p in result['pdfs'].items():
        lines.append(f"| {lang} | {p['reader_pages']} | {p['selected_visual_passes']} | "
                     f"{p['chapter_openings']} | {p['image_pages']} | {p['index_pages']} | "
                     f"{p['maximum_overfull_pt']:.5f} pt |")
    lines += ['', '## Scope and traceability', '',
        'The mathematical-event ledger distinguishes computations, proof checks, re-use checks, '
        'background readings and refutations. A recorded background reading is not a proof. '
        'Medium-confidence readings remain explicitly qualified; no automatic normalization removes '
        'uncertain or inconsistent historical forms.', '',
        'DELIVERY_MANIFEST.tsv records the SHA-256 and byte count of every delivered file except '
        'the manifest itself. The packaging script excludes the supplied scans, old records, OCR, '
        'glossary directory, original manifest, temporary renderings, bytecode and nested ZIPs.', '',
        'To reproduce this audit, use the original supplied archive with '
        '`python3 scripts/final_audit.py --original INPUT.zip`. Add `--write` to regenerate '
        'the audit reports and delivery manifest. Add `--package OUTPUT.zip` to verify '
        'an already-created archive against its embedded manifest.', '']
    (ROOT / 'FINAL_AUDIT.md').write_text('\n'.join(lines))
    paths = [p for p in deliverables() if p.name != 'DELIVERY_MANIFEST.tsv']
    with (ROOT / 'DELIVERY_MANIFEST.tsv').open('w', newline='') as stream:
        writer = csv.DictWriter(stream, fieldnames=['path', 'bytes', 'sha256'], delimiter='\t',
                                lineterminator='\n')
        writer.writeheader()
        for path in paths:
            data = path.read_bytes()
            writer.writerow({'path': path.relative_to(ROOT).as_posix(),
                             'bytes': len(data), 'sha256': sha(data)})
    # Check newly written reports too; do not let report generation bypass privacy QA.
    assert not privacy_findings(deliverables())['findings']


def package_check(path):
    assert path.stat().st_size < 500_000_000
    with zipfile.ZipFile(path) as archive:
        assert archive.testzip() is None
        names = archive.namelist()
        assert len(names) == len(set(names))
        assert all(not any(p in EXCLUDED for p in Path(n).parts)
                   and Path(n).suffix not in {'.zip', '.pyc'} for n in names)
        rows = list(csv.DictReader(io.StringIO(archive.read('DELIVERY_MANIFEST.tsv').decode()),
                                   delimiter='\t'))
        assert set(names) == {r['path'] for r in rows} | {'DELIVERY_MANIFEST.tsv'}
        for row in rows:
            data = archive.read(row['path'])
            assert len(data) == int(row['bytes']) and sha(data) == row['sha256'], row['path']
        return {'status': 'PASS', 'files': len(names), 'bytes': path.stat().st_size,
                'sha256': sha(path.read_bytes()), 'embedded_manifest_verified': len(rows)}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--original', type=Path, required=True)
    parser.add_argument('--write', action='store_true')
    parser.add_argument('--package', type=Path)
    args = parser.parse_args()
    result = audit(args.original)
    if args.write:
        write_reports(result)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    if args.package:
        print(json.dumps({'package': package_check(args.package)}, ensure_ascii=False))


if __name__ == '__main__':
    main()
