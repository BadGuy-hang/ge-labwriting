from pathlib import Path
import json,sys,hashlib
from collections import Counter
audit=Path(__file__).resolve().parent/'audit'
def read(p):return json.loads(Path(p).read_text(encoding='utf8'))
def diff(old,new):
 a,b=old['rows'],new['rows']
 return dict(added=sorted(b.keys()-a.keys()),retired=sorted(a.keys()-b.keys()),changed=sorted(i for i in a.keys()&b.keys() if a[i]!=b[i]))
m=read(audit/'manifest.json')
s=read(audit/'stats.json')
rs=[json.loads(l) for l in (audit/'inventory.jsonl').read_text(encoding='utf8').splitlines()]
assert len(rs)==len(m['rows'])==s['units']
def h(o):return hashlib.sha256(json.dumps(o,sort_keys=True,ensure_ascii=False).encode()).hexdigest()
assert h(m['rows'])==m['snapshot']
for r in rs:
 assert h(r['payload'])==r['sha256']
 assert h({k:v for k,v in r.items() if k not in ('locator','source_sha256','fingerprint')})==r['fingerprint']==m['rows'][r['id']]
 assert not any(r[k] for k in ['allow_export','allow_fact_transfer','allow_training','allowed_stages'])
for name,val in read(audit/'sources.json').items():
 assert hashlib.sha256((audit.parents[2]/name).read_bytes()).hexdigest()==val,name
assert len([r for r in rs if r['id'].startswith('S')])==189
assert len([r for r in rs if r['kb']=='K03' and r['meta'].get('teacher_changed')])==3
assert sum(len(x['meta'].get('marks',[])) for x in rs)==65
assert not any(diff(m,m).values())
test={'rows':m['rows'].copy()};test['rows'].pop('S001');test['rows']['S002']='x';test['rows']['DEMO']='y'
assert diff(m,test)==dict(added=['DEMO'],changed=['S002'],retired=['S001'])
print('PASS',m['snapshot'],s['kb'],s['status'])
if len(sys.argv)>1:print(json.dumps(diff(read(sys.argv[1]),m),ensure_ascii=False))

