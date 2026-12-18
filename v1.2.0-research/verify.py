from pathlib import Path
import os, json,re,hashlib,collections
os.chdir(Path(__file__).parent)
def rows(p):
 with open(p,encoding='utf8') as f:
  for l in f:yield json.loads(l)
def key(t):return re.sub(r'\W+','',t.casefold())
seen={}; expected=set(); c=collections.Counter(); book={}; manual=set()
for i,(r,x) in enumerate(zip(rows('index.jsonl'),rows('pararev_full_without_annotation.jsonl'),strict=True),1):
 assert r['line']==i and r['id']==x['id_paragraph']
 part=r['split']
 for k in ('id_source','id_target'):
  assert book.setdefault(x[k],part)==part
 for k in ('parag_1','parag_2'):
  t=key(x[k])
  if t: assert seen.setdefault(t,part)==part
 if r['manual']:assert part=='test';manual.add(r['id'])
 if r['status']=='candidate':expected.add(i)
 c[r['status']]+=1
for r in rows('manual_eval.jsonl'):
 assert r['id'] in manual and seen[key(r['source'])]=='test' and seen[key(r['target'])]=='test'
for r in rows('review_pool.jsonl'):
 assert not r['approved'] and r['split'] in ['train','dev']
 expected.remove(r['line'])
 assert seen[key(r['source'])]==seen[key(r['target'])]==r['split']
assert not expected
print('OK',i,len(manual),c)
Path('SHA256SUMS.txt').write_text(''.join(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+p.name+'\n' for p in sorted(Path().iterdir()) if p.suffix in {'.json','.jsonl','.py'}),encoding='utf8')

