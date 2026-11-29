"""Display paired page sources and record only explicitly supplied Japanese edits."""
import argparse, json, re
from pathlib import Path
import review

def pair(page):
    print("=== CORRECTED ENGLISH ===")
    review.show("en",page)
    print("=== JAPANESE ===")
    review.show("ja",page)
    changes=[r for r in review.read_tsv("CORRECTIONS.tsv") if r["language"]=="en" and r["pdf_page"]==str(page)]
    if changes:
        print("=== ENGLISH CORRECTION LOCATORS (NOT INDEPENDENT EVIDENCE) ===")
        for r in changes:print(json.dumps({k:r[k] for k in ["kind","old","new","reason"]},ensure_ascii=False))

def commit(page,printed,notes,changes=None,terms=None,events=None):
    changes=changes or []
    # Simulate every source replacement before the sequential writer runs.
    simulated={}
    for c in changes:
        if "crop_box" in c:continue
        relative=c.get("file","sources/mikami1913_ja.tex")
        s=simulated.get(relative,(review.ROOT/relative).read_text())
        if c.get("scope","page")=="page":
            ms=list(re.finditer(r"\\scanpage\{(\d+)\}",s))
            ix=next(i for i,m in enumerate(ms) if int(m[1])==page)
            a=ms[ix].start();b=ms[ix+1].start() if ix+1<len(ms) else s.index(r"\end{document}")
        else:a,b=0,len(s)
        part=s[a:b];assert part.count(c["old"])==1,(page,c["old"],part.count(c["old"]))
        simulated[relative]=s[:a]+part.replace(c["old"],c["new"],1)+s[b:]
    review.commit(dict(language="ja",page=page,printed=printed,notes=notes,changes=changes,events=events or []))
    if terms:
        with (review.ROOT/"TERMS_ja.md").open("a") as f:
            for source,target,reason in terms:
                f.write(f"| {source} | {target} | {reason}; PDF {page}. |\n")

if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("page",type=int);a=p.parse_args();pair(a.page)
