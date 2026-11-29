"""Package current deliverables without reproducing supplied source material."""
from pathlib import Path
from datetime import datetime, timezone, timedelta
import argparse, csv, json, zipfile
ROOT=Path(__file__).resolve().parent.parent
EXCLUDED={'scans','records','ia_text','terms','_review_tmp','__pycache__','MANIFEST.tsv'}
def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--checkpoint',type=int)
    parser.add_argument('--output',type=Path,required=True)
    args=parser.parse_args()
    now=datetime.now(timezone.utc)
    if args.checkpoint:
        start=datetime.strptime((ROOT/'progress.log').read_text().splitlines()[0],'%Y-%m-%d %H:%M:%S UTC').replace(tzinfo=timezone.utc)
        due=start+timedelta(minutes=45*args.checkpoint)
        pauses=ROOT/'work_pauses.tsv'
        if pauses.exists():
            for pause in csv.DictReader(pauses.open(),delimiter='\t'):
                begin=datetime.strptime(pause['start_utc'],'%Y-%m-%d %H:%M:%S UTC').replace(tzinfo=timezone.utc)
                end=datetime.strptime(pause['end_utc'],'%Y-%m-%d %H:%M:%S UTC').replace(tzinfo=timezone.utc)
                if begin<due: due+=end-begin
        if now<due: raise SystemExit('Checkpoint interval not yet reached')
    assert not args.output.exists(),'Never overwrite a checkpoint or final package'
    args.output.parent.mkdir(parents=True,exist_ok=True)
    files=[p for p in ROOT.rglob('*') if p.is_file() and not any(x in EXCLUDED for x in p.relative_to(ROOT).parts) and p.suffix not in {'.zip','.pyc'}]
    with zipfile.ZipFile(args.output,'x',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
        for p in sorted(files):z.write(p,p.relative_to(ROOT).as_posix())
    assert args.output.stat().st_size<500_000_000
    with zipfile.ZipFile(args.output) as z: assert z.testzip() is None
    print(json.dumps({'name':args.output.name,'bytes':args.output.stat().st_size,'files':len(files),'created_utc':now.strftime('%Y-%m-%d %H:%M:%S UTC')}))
if __name__=='__main__':main()
