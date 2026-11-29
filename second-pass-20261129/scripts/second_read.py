"""Native-scan correction audit. Verdicts are entered by the reviewer, never inferred."""
from pathlib import Path
import argparse,csv,hashlib,json,os,sys
from PIL import Image
import review
ROOT=review.ROOT
FIELDS=['row','language','pdf_page','date_utc','status','confidence','scan_region','finding','row_sha256']
def rows():return review.read_tsv('CORRECTIONS.tsv')
def digest(r):return hashlib.sha256(json.dumps({k:v for k,v in r.items() if k!='confidence'},sort_keys=True,ensure_ascii=False).encode()).hexdigest()
def show(page):
 for i,r in enumerate(rows(),1):
  if r['pdf_page']==str(page):
   print(f"\n=== C{i:04} | {r['language']} | {r['kind']} | {r['confidence']} ===")
   for k in ['file','line','old','new','reason','evidence']:print(k.upper()+': '+r[k])
def prepare(page):
 im=Image.open(ROOT/f'scans/DevelopmentOfMat01MikaUMic_{page-1:04}.jp2').convert('RGB')
 d=ROOT/'_review_tmp';d.mkdir(exist_ok=True)
 im.save(d/f'second_{page:03}.png')
 print(json.dumps({'page':page,'native_size':im.size,'image':f'_review_tmp/second_{page:03}.png'}))
def mark(page,verdicts,region,notes):
 rr=rows();done={int(r['row']) for r in review.read_tsv('SECOND_READ.tsv')}
 ids=[v[0] for v in verdicts]
 assert len(ids)==len(set(ids))
 pending={i for i,r in enumerate(rr,1) if r['pdf_page']==str(page) and 'pending' in r['confidence']}
 assert set(ids)==pending,(page,sorted(pending-set(ids)),sorted(set(ids)-pending))
 timestamp=review.now();out=[]
 for i,confidence,status,finding in verdicts:
  assert i not in done,(i,'already audited')
  assert confidence in {'high','medium','low'} and status in {'confirmed','amended','withdrawn'}
  r=rr[i-1];assert r['pdf_page']==str(page)
  r['confidence']=confidence+'; '+status+'; second reading '+timestamp
  out.append(dict(row=i,language=r['language'],pdf_page=page,date_utc=timestamp,status=status,confidence=confidence,scan_region=region,finding=finding,row_sha256=digest(r)))
 tmp=ROOT/'CORRECTIONS.tsv.tmp'
 with tmp.open('w',encoding='utf-8',newline='') as f:
  w=csv.DictWriter(f,fieldnames=review.FIELDS,delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(rr)
 os.replace(tmp,ROOT/'CORRECTIONS.tsv')
 review.append_tsv('SECOND_READ.tsv',FIELDS,out)
 with (ROOT/'SECOND_READ.md').open('a',encoding='utf-8') as f:
  f.write(f'\n## PDF page {page:03} — {timestamp}\n\n{notes}\n\nRows: '+', '.join(f'C{i:04}' for i in ids)+'.\n')
 with (ROOT/'progress.log').open('a',encoding='utf-8') as f:f.write(f'second {page} done {timestamp}\n')
 print(json.dumps({'audited_page':page,'rows':len(ids),'time':timestamp}))
def amend(lang,page,old,new,reason,evidence,kind='translation',printed='',scope='page'):
 relative=f'sources/mikami1913_{lang}.tex';p=ROOT/relative
 s=p.read_text();_,a,b=review.section(lang,page)
 if scope=='document':a,b=0,len(s)
 part=s[a:b];assert part.count(old)==1,(page,old,part.count(old))
 line=s[:a+part.index(old)].count('\n')+1
 p.write_text(s[:a]+part.replace(old,new,1)+s[b:])
 r=dict(file=relative,language=lang,pdf_page=page,printed_page=printed,line=line,old=old,new=new,reason=reason,evidence=evidence,kind=kind,confidence='pending second reading')
 review.append_tsv('CORRECTIONS.tsv',review.FIELDS,[r]);review.summary()
 print(json.dumps({'added_row':len(rows()),'page':page,'language':lang}))
def main():
 p=argparse.ArgumentParser();p.add_argument('page',type=int);p.add_argument('--prepare',action='store_true');a=p.parse_args()
 show(a.page)
 if a.prepare:prepare(a.page)
if __name__=='__main__':main()
