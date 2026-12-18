"""Portable verifier for Phase 2. Only Python standard library is required."""
from pathlib import Path
import json,csv,sqlite3,hashlib,re,sys
from collections import Counter
if not __debug__:raise RuntimeError('Run without -O')
here=Path(__file__).resolve().parent
def sha(v):return hashlib.sha256(v if isinstance(v,bytes) else v.encode()).hexdigest()
def js(x):return json.dumps(x,sort_keys=True,ensure_ascii=False,allow_nan=False)
def read(f):return f.read_text('utf-8-sig')
def load(f):return [json.loads(x) for x in read(f).splitlines()]
def table(f):
    with f.open(encoding='utf-8-sig',newline='') as fp:return list(csv.DictReader(fp))
def snapshot(name):
    assert re.fullmatch('[0-9a-f]{16}',name)
    return here/'snapshots'/name
def check_card(c,ledger,props,held):
    assert set(c)==set(props)
    for k,p in props.items():
        v=c[k]
        if 'const' in p:assert js(v)==js(p['const'])
        if 'enum' in p:assert v in p['enum']
        if 'pattern' in p:assert re.fullmatch(p['pattern'],v)
        if p.get('type')=='array':assert isinstance(v,list) and v and v==sorted(set(v))
        if p.get('type')=='string':assert isinstance(v,str) and v.strip()
    assert c['sha256']==sha(js({k:v for k,v in c.items() if k!='sha256'}))
    assert 0<c['tokens']<=180 and c['id'].startswith(c['kb']+'-')
    assert c['scope']=='local_only' and not c['revoked'] and c['platforms']==['local_dev']
    assert all(c[k] is False for k in ['allow_runtime','allow_training','allow_export','allow_fact_transfer'])
    assert c['stage'] in {'K01':['style'],'K02':['style','draft_check'],'K04':['draft_check'],'K06':['letter'],'K07':['style']}[c['kb']]
    assert (c['section']=='letter')==(c['kb']=='K06')
    assert not set(c['source_family_ids'])&set(held)
    refs=[ledger[q] for q in c['source_ids']]
    assert {r['family'] for r in refs}==set(c['source_family_ids'])
    assert {r['group'] for r in refs}==set(c['source_groups'])
    assert all(r['action']=='derived_only' and r['kb']!='K03' and c['id'] in r['cards'].split() for r in refs)
    if c['origin']=='paper_phrase':assert len(set(c['source_family_ids']))>=3
    if c['origin']=='si_heading':assert all(':si:' in q for q in c['source_ids'])
    if c['origin']=='revision_intent':assert all(r['kb'] in ['K02','K06'] for r in refs)
    assert not re.search(r'@|https?://|10\.\d{4,}/|\bR1-[PG]\d+',js(c))
def verify(root):
    meta=json.loads(read(root/'manifest.json'))
    assert sha(js(meta['inputs']))[:16]==meta['release']
    files={f.relative_to(root).as_posix():sha(f.read_bytes()) for f in root.rglob('*') if f.is_file() and f!=root/'manifest.json'}
    assert files==meta['files'],'Snapshot file set or digest mismatch'
    stats=json.loads(read(root/'stats.json'));assert stats['release']==meta['release']
    assert stats['phase1']==meta['phase1']
    p=root/'private';k=root/'local'
    ledger={x['id']:x for x in table(p/'sources.csv')}
    assert len(ledger)==stats['raw']
    seg=load(p/'segments.jsonl');assert len(seg)==len({x['uid'] for x in seg})==stats['segments']
    assert Counter(q for x in seg for q in x['parents'])==Counter({i:int(d['segments']) for i,d in ledger.items() if d['kb'] in ('K01','K07')})
    for x in seg:
        assert sha(x['text'])==x['sha256'] and x['parents'] and not x['allow_retrieval']
        assert all(ledger[q]['group']==x['group'] for q in x['parents'])
        assert not x['eligible_phrase'] or (x['weight']>0 and not x['flags'] and x['family'] not in stats['held'])
    rev=table(p/'revisions.csv')
    assert {x['id'] for x in rev}=={i for i,r in ledger.items() if r['kb'] in ('K02','K06')}
    reg=load(p/'regression.jsonl')
    assert {r['id'] for r in reg}=={q for q,d in ledger.items() if d['action']=='regression_only'}
    assert len(reg)==23 and {r['group'] for r in reg}=={'round:01'}
    parents={r['id'] for r in reg if 'marks' not in r['meta']}
    assert len(parents)==7 and all(r['meta'].get('parent',r['id']) in parents for r in reg)
    assert sorted(q for r in reg for q in r['meta'].get('marks',[]))==[f'{n:03d}' for n in range(1,66)]
    cards=load(k/'knowledge.jsonl')
    assert len(cards)==len(meta['cards'])==stats['cards']
    assert {c['id']:c['sha256'] for c in cards}==meta['cards']
    props=json.loads(read(k/'schema.json'))['properties']
    for c in cards:check_card(c,ledger,props,stats['held'])
    db=sqlite3.connect((k/'knowledge.sqlite').as_uri()+'?mode=ro',uri=True)
    try:
        assert db.execute('PRAGMA integrity_check').fetchone()==('ok',)
        assert not db.execute('PRAGMA foreign_key_check').fetchall()
        assert not db.execute('SELECT * FROM runtime').fetchall()
        assert [json.loads(r[0]) for r in db.execute('SELECT payload FROM cards ORDER BY id')]==cards
        assert set(db.execute('SELECT * FROM provenance'))=={(c['id'],q,ledger[q]['family']) for c in cards for q in c['source_ids']}
        for stage in ('style','draft_check','letter'):
            assert sorted(db.execute('SELECT id,kb,section,topic,tokens FROM dev_'+stage))==sorted((c['id'],c['kb'],c['section'],c['topic'],c['tokens']) for c in cards if c['stage']==stage)
    finally:db.close()
    return meta
def diff(old,new):
    a,b=old['cards'],new['cards']
    return dict(added=sorted(b.keys()-a.keys()),removed=sorted(a.keys()-b.keys()),changed=sorted(k for k in a.keys()&b.keys() if a[k]!=b[k]))
if __name__=='__main__':
    name=read(here/'CURRENT').strip()
    meta=verify(snapshot(name))
    assert name==meta['release']
    print('OK',name,len(meta['cards']))
    if len(sys.argv)>1:print(js(diff(verify(snapshot(sys.argv[1])),meta)))

