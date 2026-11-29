"""Sequential review tools. Run from the package root; no readings are inferred."""
from pathlib import Path
import argparse, collections, csv, hashlib, json, re, shutil, sys
from datetime import datetime, timezone
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent.parent
FIELDS = ['file','language','pdf_page','printed_page','line','old','new','reason','evidence','kind','confidence']
EVENT_FIELDS = ['id','date_utc','who','how','result','where']
FIG_FIELDS = ['file','pdf_page','what','verdict','reason']
WHO = 'GPT-6 Astra, ChatGPT Pro mode, this run'

def now():
    return datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M:%S UTC')

def read_tsv(name):
    p = ROOT / name
    return list(csv.DictReader(p.open(encoding='utf-8',newline=''), delimiter='\t')) if p.exists() else []

def append_tsv(name,fields,rows):
    p=ROOT/name
    new=not p.exists()
    with p.open('a',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=fields,delimiter='\t',lineterminator='\n')
        if new: w.writeheader()
        w.writerows(rows)

def section(lang,page):
    s=(ROOT/f'sources/mikami1913_{lang}.tex').read_text()
    ms=list(re.finditer(r'\\scanpage\{(\d+)\}',s))
    for i,m in enumerate(ms):
        if int(m[1])==page:
            end=ms[i+1].start() if i+1<len(ms) else s.index('\\end{document}')
            return s,m.start(),end
    return s,None,None

def show(lang,page):
    s,a,b=section(lang,page)
    if a is None:
        print('NO SCANPAGE SECTION; existing comments:')
        for line in s.splitlines():
            if re.match(fr'% PDF page {page}:',line): print(line)
    else:
        line=s[:a].count('\n')+1
        for i,t in enumerate(s[a:b].splitlines(),line): print(f'{i}: {t}')

def render(page,width=1650):
    p=ROOT/f'scans/DevelopmentOfMat01MikaUMic_{page-1:04}.jp2'
    im=Image.open(p).convert('RGB')
    d=ROOT/'_review_tmp';d.mkdir(exist_ok=True)
    im.resize((width,round(im.height*width/im.width)),Image.Resampling.LANCZOS).save(d/f'p{page:03}.jpg',quality=94)
    print(json.dumps({'page':page,'native_size':im.size,'preview':f'_review_tmp/p{page:03}.jpg'}))

def crop(page,box,name,width=None):
    im=Image.open(ROOT/f'scans/DevelopmentOfMat01MikaUMic_{page-1:04}.jp2').convert('RGB')
    c=im.crop(tuple(box))
    if width: c=c.resize((width,round(c.height*width/c.width)),Image.Resampling.LANCZOS)
    d=ROOT/'_review_tmp';d.mkdir(exist_ok=True)
    c.save(d/f'{name}.png')
    print(json.dumps({'page':page,'box':box,'preview':f'_review_tmp/{name}.png'}))

def summary():
    records=[json.loads(t) for t in (ROOT/'review_records.jsonl').read_text().splitlines()] if (ROOT/'review_records.jsonl').exists() else []
    changes=read_tsv('CORRECTIONS.tsv')
    out=['# Second-pass check record','', '## Totals','', '| Language | Pages completed | Pages without a source change | Corrections |','|---|---:|---:|---:|']
    for lang in ['en','ja','build']:
        rr=[r for r in records if r['language']==lang]
        cc=[c for c in changes if c['language']==lang]
        changed={int(c['pdf_page']) for c in cc if str(c['pdf_page']).isdigit()}
        out.append(f'| {lang} | {len(rr)} | {sum(r["page"] not in changed for r in rr)} | {len(cc)} |')
    out+=['','| Language | Kind | Changes |','|---|---|---:|']
    for (lang,kind),n in sorted(collections.Counter((c['language'],c['kind']) for c in changes).items()):out.append(f'| {lang} | {kind} | {n} |')
    out+=['','A page is counted only after its explicit review entry. The no-change count means no page-specific correction row; global preamble changes recorded as PDF page 0 are excluded from that count. Counts include refinements and withdrawals as separately recorded changes, rather than treating every row as a distinct error.','', (ROOT/'notation_inventory.md').read_text()]
    global_changes=[(i,c) for i,c in enumerate(changes,1) if c['pdf_page']=='0']
    if global_changes:
        out+=['','## Global source changes — PDF page 000','',
              'These preamble corrections apply across the readers. Their individual evidence and second-reading verdicts are in CORRECTIONS.tsv and SECOND_READ.tsv.','']
        for i,c in global_changes:
            out.append(f'- C{i:04} ({c["language"]}; {c["kind"]}): {c["reason"]}')
    for r in records:
        cc=[c for c in changes if c['language']==r['language'] and str(c['pdf_page'])==str(r['page'])]
        counts=', '.join(f'{k}: {v}' for k,v in sorted(collections.Counter(c['kind'] for c in cc).items())) or '0'
        out+=['',f'## {r["language"].upper()} — PDF page {r["page"]:03}','',f'Reviewer: {WHO}. Completed: {r["time"]}.',f'Corrections by kind: {counts}.','',r['notes']]
    (ROOT/'CHECK_RECORD.md').write_text('\n'.join(out)+'\n')

def commit(data):
    if shutil.disk_usage(ROOT).free < 16_000_000:
        raise RuntimeError("Insufficient free space for a complete page commit; no writes performed")
    lang=data['language'];page=int(data['page'])
    records=[json.loads(t) for t in (ROOT/'review_records.jsonl').read_text().splitlines()] if (ROOT/'review_records.jsonl').exists() else []
    last=max((r['page'] for r in records if r['language']==lang),default=0)
    assert page==last+1,(page,last)
    if lang=='ja':assert max(r['page'] for r in records if r['language']=='en')==366
    timestamp=now()
    rows=[]
    for c in data.get('changes',[]):
        relative=c.get('file',f'sources/mikami1913_{lang}.tex')
        path=ROOT/relative
        if 'crop_box' in c:
            scan_page=c.get('scan_page',page)
            im=Image.open(ROOT/f'scans/DevelopmentOfMat01MikaUMic_{scan_page-1:04}.jp2')
            cropped=im.crop(tuple(c['crop_box']))
            if c.get('exclude_boxes'):
                # Compound figures may surround prose. Exclude only specified
                # native-coordinate rectangles outside the figure, preserving
                # every other native pixel without resampling.
                cropped=cropped.convert('RGBA')
                draw=ImageDraw.Draw(cropped)
                x0,y0,_,_=c['crop_box']
                for ex0,ey0,ex1,ey1 in c['exclude_boxes']:
                    draw.rectangle((ex0-x0,ey0-y0,ex1-x0-1,ey1-y0-1),fill=(0,0,0,0))
            cropped.save(path)
            rows.append(dict(file=relative,language=lang,pdf_page=page,printed_page=data.get('printed',''),line=c.get('line','figure asset'),old=c.get('old','absent'),new=c.get('new',f'crop {c["crop_box"]}'),reason=c['reason'],evidence=c['evidence'],kind='figure',confidence='pending second reading'))
            continue
        s=path.read_text()
        if c.get('scope','page')=='page' and relative.endswith('.tex'):
            _,a,b=section(lang,page)
            assert a is not None
        else:a,b=0,len(s)
        old,new=c['old'],c['new'];part=s[a:b]
        assert part.count(old)==1,(old,part.count(old))
        index=a+part.index(old)
        line=s[:index].count('\n')+1
        path.write_text(s[:a]+part.replace(old,new,1)+s[b:])
        rows.append(dict(file=relative,language=lang,pdf_page=c.get('record_page',page),printed_page=c.get('printed_page',data.get('printed','')),line=c.get('line',line),old=old,new=new,reason=c['reason'],evidence=c['evidence'],kind=c['kind'],confidence='pending second reading'))
    append_tsv('CORRECTIONS.tsv',FIELDS,rows)
    for e in data.get('events',[]):
        e.update(date_utc=timestamp,who=WHO)
        append_tsv('CHECK_EVENTS.tsv',EVENT_FIELDS,[e])
    append_tsv('FIGURES.tsv',FIG_FIELDS,data.get('figures',[]))
    record={'language':lang,'page':page,'printed':data.get('printed',''),'time':timestamp,'notes':data['notes']}
    with (ROOT/'review_records.jsonl').open('a',encoding='utf-8') as f:f.write(json.dumps(record,ensure_ascii=False)+'\n')
    summary()
    with (ROOT/'progress.log').open('a',encoding='utf-8') as f:f.write(f'{lang} {page} done {timestamp}\n')
    print(json.dumps({'committed':f'{lang} {page}','changes':len(rows),'time':timestamp}))

def main():
    p=argparse.ArgumentParser();p.add_argument('command',choices=['show','render','crop','commit','summary']);p.add_argument('--lang',default='en');p.add_argument('--page',type=int);p.add_argument('--width',type=int);p.add_argument('--box',type=int,nargs=4);p.add_argument('--name')
    a=p.parse_args()
    if a.command=='show':show(a.lang,a.page)
    elif a.command=='render':render(a.page,a.width or 1650)
    elif a.command=='crop':crop(a.page,a.box,a.name,a.width)
    elif a.command=='commit':commit(json.load(sys.stdin))
    else:summary()

if __name__=='__main__':main()
