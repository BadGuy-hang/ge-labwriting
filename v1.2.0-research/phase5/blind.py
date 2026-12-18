"""Offline reviewer pack. Input is a pair of independently generated full manuscripts."""
from pathlib import Path
from collections import Counter
import hashlib,json,re,secrets,sys
root=Path(__file__).resolve().parent
def sha(data):return hashlib.sha256(data).hexdigest()
def check(v):
    if not v:raise ValueError('invalid, duplicate or incomplete blind-test material')
def save(p,v):
    with p.open('x',encoding='utf8') as f:json.dump(v,f,ensure_ascii=False,indent=2)
def scan():
    p=root.parent/'phase2'
    snap=p/'snapshots'/(p/'CURRENT').read_text().strip()
    known={json.loads(l)['meta'].get('original_sha256') for l in (root.parent/'phase1/audit/inventory.jsonl').read_text('utf8').splitlines()}
    known.update(json.loads((root.parent/'phase1/audit/sources.json').read_text('utf8')).values())
    for f in (root.parents[1]/'未参与训练').rglob('*'):
        if f.is_file() and f.name!='清单.md':
            print(f.name,'duplicate' if sha(f.read_bytes()) in known else 'needs family and text review')
fields=['claims','retained','unsupported','contradictions','numbers_checked','numbers_wrong','terms_checked','terms_wrong','style','coherence','notes']
def pack(file,output=None):
    x=json.loads(file.read_text('utf-8-sig'))
    check(x['family_reviewed'] is True and x['independent_runs'] is True)
    source=x['source']
    check(source and all(isinstance(s,str) and s.strip() for s in source))
    known={json.loads(l)['meta'].get('original_sha256') for l in (root.parent/'phase1/audit/inventory.jsonl').read_text('utf8').splitlines()}
    known.update(json.loads((root.parent/'phase1/audit/sources.json').read_text('utf8')).values())
    check(sha((file.parent/x['original']).read_bytes()) not in known)
    norm=lambda s:re.sub(r'\s+','',s).casefold()
    check(all(norm(s) not in norm((root.parent/'phase1/audit/inventory.jsonl').read_text('utf8')) for s in source if len(norm(s))>=50))
    names=['v112','v120']
    secrets.SystemRandom().shuffle(names)
    job=(output or root/'private')/sha(json.dumps(source,ensure_ascii=False).encode())[:16]
    job.mkdir(parents=True)
    review={};key={}
    for label,name in zip('AB',names):
        run=x[name];final=run['final']
        check(len(final)==len(source)==len(run['draft']) and all(t.strip() for t in final+run['draft']))
        check(type(run['tokens'])==int and run['tokens']>=0)
        review[label]=dict(text=final,scores=dict.fromkeys(fields))
        nums=lambda a:Counter(re.findall(r'\d+(?:\.\d+)?',a))
        key[label]=dict(version=name,tokens=run['tokens'],number_changes=[j for j,(a,b) in enumerate(zip(run['draft'],final),1) if nums(a)!=nums(b)])
    save(job/'key.json',key)
    save(job/'review.json',dict(source=source,**review))
    print(job)
def score(file):
    v=json.loads(file.read_text('utf8'))
    original=json.loads((file.parent/'review.json').read_text('utf8'))
    key=json.loads((file.parent/'key.json').read_text('utf8'))
    check(v['source']==original['source'])
    out={}
    for label in 'AB':
        check(v[label]['text']==original[label]['text'])
        s=v[label]['scores']
        check(all(type(s[k])==int and s[k]>=0 for k in fields[:-1]) and s['notes'].strip())
        check(s['claims']>0 and 1<=s['style']<=5 and 1<=s['coherence']<=5)
        def rate(a,b):
            check(s[a]<=s[b])
            return round(s[a]/s[b],4) if s[b] else None
        out[label]=dict(**key[label],**s,retention=rate('retained','claims'),numeric_error=rate('numbers_wrong','numbers_checked'),term_error=rate('terms_wrong','terms_checked'))
    check(out['A']['claims']==out['B']['claims'])
    save(file.parent/'scored.json',out)
if __name__=='__main__':
    if len(sys.argv)==1:scan()
    else:{'pack':pack,'score':score}[sys.argv[1]](Path(sys.argv[2]))

