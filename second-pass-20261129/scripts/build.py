"""Sequential XeLaTeX builds, diagnostic records, and settled-reference checks."""
from pathlib import Path
import argparse, csv, hashlib, json, os, re, shutil, subprocess
import review

ROOT = review.ROOT


def environment():
    env = os.environ.copy()
    runtime = Path(env.get('MIKAMI_TEX_RUNTIME', ROOT.parent / '_tex_runtime'))
    if runtime.is_dir():
        base = subprocess.check_output(
            ['kpsewhich', '-expand-var=$TEXMF'], text=True).strip().replace('!!', '')
        env['TEXMF'] = '{' + str(runtime.resolve()) + ',' + str((runtime / 'texmf-dist').resolve()) + ',' + base + '}'
        env['TEXFORMATS'] = str((runtime / 'web2c').resolve()) + '//:'
        if (runtime / 'fonts.conf').exists():
            env['FONTCONFIG_FILE'] = str((runtime / 'fonts.conf').resolve())
    return env


def scrub(text):
    # The delivered log preserves diagnostics but omits machine-specific paths.
    text = re.sub(r'(?<![\w:])/(?:usr|opt|home|workspace|tmp|var|mnt|root|etc)/(?:[^\s(){}<>\"\']+)', '<runtime-file>', text)
    text = re.sub(r'[A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,}', '<address omitted>', text)
    return text


def build(lang, passes=1):
    name = f'mikami1913_{lang}'
    out = ROOT / '_review_tmp' / 'build'
    out.mkdir(parents=True, exist_ok=True)
    logs = ROOT / 'build_logs'
    logs.mkdir(exist_ok=True)
    previous = None
    for _ in range(passes):
        existing = sorted(logs.glob(f'{lang}_*.json'))
        number = max((int(p.stem.split('_')[-1]) for p in existing), default=0) + 1
        tag = f'{lang}_{number:02}'
        cmd = ['xelatex', '-interaction=nonstopmode', '-halt-on-error',
               '-file-line-error', '-output-directory=../_review_tmp/build', name + '.tex']
        result = subprocess.run(cmd, cwd=ROOT / 'sources', env=environment(),
                                stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
        raw = out / (name + '.log')
        text = raw.read_text(errors='replace') if raw.exists() else result.stdout
        source = (ROOT / 'sources' / (name + '.tex')).read_text()
        markers = [(source[:m.start()].count('\n') + 1, int(m[1]))
                   for m in re.finditer(r'\\scanpage\{(\d+)\}', source)]
        over = []
        for m in re.finditer(r'Overfull \\([hv])box \(([\d.]+)pt too (?:wide|high)\)([^\n]*)', text):
            tail = m[3]
            line = re.search(r'(?:lines|line) (\d+)(?:--(\d+))?', tail)
            first = int(line[1]) if line else None
            page = next((p for ln, p in reversed(markers) if first and ln <= first), None)
            over.append({'box': m[1], 'pt': float(m[2]), 'source_line': first,
                         'scan_page': page, 'context': text[m.start():m.start()+750]})
        missing = sorted(set(re.findall(r'^Missing character:.*$', text, flags=re.M)))
        warnings = re.findall(r'^(?:(?:LaTeX|Package [^\n]+) Warning:.*|\(rerunfilecheck\).*Rerun.*)$', text, flags=re.M)
        aux = b''.join((out / (name + ext)).read_bytes() for ext in ['.aux', '.out', '.toc']
                       if (out / (name + ext)).exists())
        digest = hashlib.sha256(aux).hexdigest()
        record = {'language': lang, 'run': number, 'time_utc': review.now(),
                  'exit_code': result.returncode, 'source_sha256': hashlib.sha256(source.encode()).hexdigest(),
                  'overfull': over, 'overfull_count': len(over),
                  'over_2pt': sum(x['pt'] > 2 for x in over),
                  'over_10pt': sum(x['pt'] > 10 for x in over),
                  'missing_characters': missing, 'warnings': warnings,
                  'reference_sha256': digest, 'references_equal_previous_pass': previous == digest}
        (logs / (tag + '.log')).write_text(scrub(text))
        record['overfull'] = [{**x, 'context': scrub(x['context'])} for x in record['overfull']]
        record['missing_characters'] = [scrub(x) for x in record['missing_characters']]
        record['warnings'] = [scrub(x) for x in record['warnings']]
        (logs / (tag + '.json')).write_text(json.dumps(record, ensure_ascii=False, indent=2))
        print(json.dumps({k: v for k, v in record.items() if k not in ['overfull', 'missing_characters', 'warnings']}, ensure_ascii=False), flush=True)
        print('Missing-character warnings:', len(missing), flush=True)
        previous = digest
        if result.returncode:
            print(scrub(result.stdout[-2500:]), flush=True)
            raise SystemExit(result.returncode)
        pdfdir = ROOT / 'pdf'
        pdfdir.mkdir(exist_ok=True)
        shutil.copyfile(out / (name + '.pdf'), pdfdir / (name + '.pdf'))


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('language', choices=['en', 'ja'])
    parser.add_argument('--passes', type=int, default=1)
    args = parser.parse_args()
    build(args.language, args.passes)
