"""Offline Phase 2 builder. Run from the original project layout. No retrieval or network."""
from pathlib import Path
import re,json,csv,hashlib,unicodedata,sqlite3,zipfile,os,tempfile
import xml.etree.ElementTree as ET
import tiktoken
from collections import Counter,defaultdict
if not __debug__:raise RuntimeError('Assertions required')
here=Path(__file__).resolve().parent
base=here.parents[1]
audit=here.parent/'phase1'/'audit'
enc=tiktoken.get_encoding('o200k_base')
def tokens(s):return len(enc.encode_ordinary(s))
def read(f):return f.read_text('utf-8-sig')
def sha(v):return hashlib.sha256(v if isinstance(v,bytes) else v.encode()).hexdigest()
def js(x):return json.dumps(x,sort_keys=True,ensure_ascii=False,allow_nan=False)
def load(f):return [json.loads(l) for l in read(f).splitlines()]
def save(f,v):f.write_text(v,encoding='utf8',newline='\n')
def dump(f,v):save(f,''.join(js(x)+'\n' for x in v))
def table(f,rows):
    with f.open('w',encoding='utf-8-sig',newline='') as out:
        w=csv.DictWriter(out,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def norm(t):return re.sub(r'\s+','',t)
def clean(t):
    # Preserve signs, superscripts, units, formulae, source numbers and citation markers.
    return re.sub(r'\s+',' ',unicodedata.normalize('NFC',t).replace('\xad','').replace('\u200b','').translate(str.maketrans({'ﬁ':'fi','ﬂ':'fl','ﬀ':'ff','ﬃ':'ffi','ﬄ':'ffl'}))).strip()
def nums(t):return Counter(re.findall(r'\d+(?:\.\d+)?',t))
manifest=json.loads(read(audit/'manifest.json'))
sourcehash=json.loads(read(audit/'sources.json'))
assert sha(js(sourcehash))==manifest['sources']
for name,digest in sourcehash.items():assert sha((base/name).read_bytes())==digest,name
rows=load(audit/'inventory.jsonl')
ix={r['id']:r for r in rows}
assert len(ix)==len(rows)==len(manifest['rows'])
for r in rows:
    assert sha(js(r['payload']))==r['sha256']
    assert sha(js({k:v for k,v in r.items() if k not in ['locator','source_sha256','fingerprint']}))==manifest['rows'][r['id']]
    assert not r['allow_fact_transfer'] and not r['allowed_stages']
allsi=load(audit/'si_trial.jsonl')
inputs={p.name:sha(p.read_bytes()) for p in [here/'build.py',here/'verify.py',here/'rules.psv',here/'patterns.psv',audit/'si_trial.jsonl',audit/'near.json',audit/'inventory.jsonl',audit/'manifest.json']}
si_files={v['paper']:next((base/'已分析文档库'/v['paper']).glob('*SI.md')) for v in allsi}
for p in si_files.values():inputs[p.name]=sha(p.read_bytes())
docx={i:next((base/'已分析文档库'/i).glob('*SI.docx')) for i in ['G24','G08']}
for p in docx.values():inputs[p.name]=sha(p.read_bytes())
inputs['tokenizer']=tiktoken.__version__

edition_checks=[]
for r in rows:
    m=r['meta']
    if r['section']!='Abstract' or 'en' not in r['payload'] or m['edition']=='本地稿':continue
    pid=m['paper']
    f=base/'已分析文档库'/pid/'main.md'
    inputs[pid+'/main.md']=sha(f.read_bytes())
    original=read(f);tmp=norm(original).lower();abstract=norm(r['payload']['en']).lower()
    markers=re.findall('accepted manuscript|author manuscript|uncorrected proof|journal pre-proof|proofs? only|article in press',original.lower())
    edition_checks.append(dict(paper=pid,edition=m['edition'],first80=abstract[:80] in tmp,last80=abstract[-80:] in tmp,marker=' '.join(sorted(set(markers))),status='hold_body'))
assert len(edition_checks)==8

inputs['sqlite_version']=sqlite3.sqlite_version
release=sha(js(inputs))[:16]
snapshots=here/'snapshots'
snapshots.mkdir(exist_ok=True)
from uuid import uuid4
target=snapshots/release
stage_dir=tempfile.TemporaryDirectory(dir=snapshots) if target.exists() else None
root=Path(stage_dir.name) if stage_dir else snapshots/('.staging-'+uuid4().hex)
private=root/'private';kb=root/'local'
for folder in (private,kb):folder.mkdir(parents=True,exist_ok=True)
sections={'Abstract':'abstract','Methods':'methods','Introduction':'introduction','Figure captions':'caption','Results and Discussion':'results','Conclusion':'conclusion','Review body':'review'}
def purpose(sec,t):
    if sec.startswith('si_') and sec!='si_method':return sec
    if sec=='si_method':sec='methods'
    if sec in ('abstract','caption','conclusion','review'):return sec
    if sec=='methods':
        ops=[('cell_assembly',r'assembl|fabricat'),('measurement',r'measur|characteriz|spectro|tested'),('preparation',r'prepar|synthesi|stirr|mix')]
    else:
        ops=[('limitation',r'however|hinder|challenge|limited by|suffer'),('contrast',r'compar|whereas|in contrast'),('interpretation',r'attributed|indicat|suggest|consistent with'),('purpose',r'we (?:design|report|propos)|herein|to investigate'),('observation',r'fig\.|figure|exhibit|observ|show')]
    return next((k for k,p in ops if re.search(p,t,re.I)),sec)
def spans(text,section):
    # Keep compact paragraphs intact. In long blocks prefer a sentence introducing a new role.
    start=0;cuts=[]
    for m in re.finditer(r'(?:[.!?](?:\d+(?:[–−,\-]\d+)*|<sup>.*?</sup>)?\s+|\n\n+)(?=[A-Z])',text):
        if re.search(r'(?i)\b(?:figs?|eqs?|no|dr|et al|e\.g|vs|ref)\.\s*$',text[:m.end()]):continue
        cuts.append(m.end())
    while tokens(text[start:])>450:
        choices=[]
        for pos in cuts:
            if pos<=start:continue
            n=tokens(text[start:pos])
            if n>450:break
            if n<110 or tokens(text[pos:])<55:continue
            nxt=text[pos:pos+100]
            bonus=55*(purpose(section,nxt)!=purpose(section,text[start:start+100]))
            if re.match(r'This |These |Such |It |They |The latter|Consequently',nxt):bonus-=100
            choices.append((bonus-abs(n-290),pos))
        if not choices:break
        end=max(choices)[1];yield start,end;start=end
    yield start,len(text)
segments=[];trace=defaultdict(list);decisions=[];cards=[];seen={};weights={}
def segment(ranges,pid,sec,txt,loc,reason):
    for a,b in spans(txt,sec):
        raw=txt[a:b];t=clean(raw);assert nums(raw)==nums(t)
        srcs=[q for j,k,q in ranges if a<k and j<b and txt[max(a,j):min(b,k)].strip()]
        assert srcs,(loc,a,b)
        group=ix[srcs[0]]['group']
        flags=set(reason)
        if 'placeholder_or_encoding' in {f for q in srcs for f in ix[q]['flags']}:flags.add('artifact')
        if tokens(t)>450:flags.add('oversize')
        if tokens(t)<25:flags.add('short')
        if re.search(r'�|[\ue000-\uf8ff]|\bxx+\b|\[\s*\]|〔图〕|@[\w-]+\.',t,re.I):flags.add('artifact')
        if re.search(r'^[a-z]|^(?:This|Such|These|It|They)\b',t):flags.add('context')
        if re.search(r'(?:\S+ ){2}.*[=]{2,}|(?:\d\s*){7,}',t):flags.add('numeric_layout')
        if not re.search(r'[.!?](?:\d+(?:[–−,\-]\d+)*|<sup>.*?</sup>)?$',t):flags.add('boundary')
        digest=sha(norm(t));key=(pid,sec,digest)
        if key in seen:flags.add('repeat')
        uid=f'{pid}:{sec}:{digest[:16]}'
        if key in seen:uid+=':'+sha(loc+str(a))[:10]
        prev=seen.setdefault(key,uid)
        unit=dict(uid=uid,paper=pid,section=sec,role=purpose(sec,t),text=t,locator=loc,offset=[a,b],parents=srcs,sha256=sha(t),tokens=tokens(t),flags=sorted(flags),duplicate_of=prev if uid!=prev else None,group=group or 'paper:'+pid,allow_retrieval=False)
        segments.append(unit)
        for src in srcs:trace[src].append(uid)
byline=defaultdict(list)
for r in rows:
    if 'en' in r['payload'] and r['section'] in sections:
        i,a,b=map(int,re.findall(r'\d+',r['locator']))
        byline[i].append((a,b,r))
source=load(base/'写作语料/语料.jsonl')
assert len(byline)==len(source)
for i,d in enumerate(source,1):
    spans1=byline[i];r=spans1[0][2];pid=d['id'];meta=r['meta'];weights[pid]=meta
    sec=sections[d['section']];text=d['text'];flags=[]
    if not meta['weight']:flags.append('history')
    if meta['edition']!='本地稿':flags.append('edition')
    if meta['genre']=='综述':flags.append('review_only')
    count=len(segments)
    for match in re.finditer(r'\S.*?(?=\n\s*\n|\Z)',text,re.S):
        a,b=match.span();parents=[z['id'] for j,k,z in spans1 if j<b and k>a]
        assert parents and all(text[j:k]==z['payload']['en'] for j,k,z in spans1)
        block=text[a:b]
        # Preserve panel sequences, split only at explicit new figure headings.
        boundaries=[0]
        if sec=='caption':boundaries.extend(m.start() for m in re.finditer(r'(?<=\. )Fig(?:ure|\.)\s+\d+\.',block))
        boundaries.append(len(block))
        for j,k in zip(boundaries,boundaries[1:]):
            segment([(l-a-j,h-a-j,z['id']) for l,h,z in spans1 if l<a+k and h>a+j],pid,sec,block[j:k],f'line:{i}@{a+j}',flags)
    assert norm(clean(text))==norm(''.join(x['text'] for x in segments[count:])),pid
body_count=len(segments)

# SI: source anchored reconstruction; no SI values go into active data.
si_labels=Counter();si_review=[];si_support={}
for pid,f in docx.items():
    n='{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
    tree=ET.fromstring(zipfile.ZipFile(f).read('word/document.xml'))
    ps=[''.join(el.text or '' for el in p.iter(n+'t')) for p in tree.iter(n+'p')]
    head,end=(35,50) if pid=='G08' else (13,20)
    assert 'experimental section' in ps[head].lower() and ps[end].startswith('2.')
    si_support[pid]=[f.name,head,end,sha(f.read_bytes())]
si_boundaries={'G08':['1. Experimental Section Preparation','Characterization of the materials:', 'Characterization of the mechanical property:', 'Finite element analysis (FEA):','Coin cell fabrication and electrochemical test:', 'Pouch cell fabrication and electrochemical test:', '2. Strain and stress distribution mechanics'],
    'G24':['1. Experimental section Synthesis','Assembly of zinc-ion hybrid supercapacitors.', 'Characterizations.', 'Electrochemical measurements.', '2. Supplementary figures and tables']}
si_method=[];si_heads={}
for i,x in enumerate(allsi):
    pid=x['paper'];src=x['children'];t=x['text'];loc=x['source']+'@'+str(x['range'][0])
    assert norm(t)==norm(''.join(ix[q]['payload']['excerpt'] for q in src))
    local=norm(clean(read(si_files[pid])))
    idx=[m.start() for m in re.finditer(r'\S',t)]
    ranges=[];cursor=0
    for q in src:
        end=cursor+len(norm(ix[q]['payload']['excerpt']))
        ranges.append((idx[cursor],idx[end-1]+1,q))
        cursor=end
    starts={0:'table' if x['label'].startswith('Table') else 'caption' if x['label']!='unlabeled' else 'fragment'}
    for mark in si_boundaries.get(pid,[]):
        if mark in t:starts[t.index(mark)]='note' if mark.startswith('2.') else 'method'
    for m in re.finditer(r'(?<=〔图〕)(?:Fig(?:ure)?|Table|Scheme) S\d+\.',t):starts[m.start()]='caption'
    for marker in ['To gain a better understanding of the electrochemical kinetics','Within an active material particle','To quantitatively unravel','During discharge, the nominal']:
        if marker in t:starts[t.index(marker)]='note'
    pos=sorted(starts)+[len(t)]
    n0=len(segments)
    for a,b in zip(pos,pos[1:]):
        st=starts[a];v=t[a:b];name=x['label'];f=['si_check']
        if st=='fragment':
            if re.fullmatch(r'S?\d{1,3}',v.strip()):st='page'
            elif re.match(r'^(?:-?\d+(?:\.\d+)?\s+){6}',v.strip()):st='axes'
            elif pid=='G08' and '1. Experimental details' in v:st='contents'
            starts[a]=st
        if st=='method':si_method.append((pid,v[:42]))
        if norm(clean(v)) not in local:f.append('check_local_alignment')
        if st in ['table','fragment','note','page','axes','contents']:f.append(st)
        if st=='caption':
            m=re.match(r'(?:Fig(?:ure)?|Table|Scheme)\s*S\d+[a-z]?',v,re.I)
            if m:name=m[0]
            si_labels[pid,name]+=1
        if st=='method':
            heading=next(mark for mark in si_boundaries[pid] if t[a:].startswith(mark))
            si_heads[pid,heading]=[q for j,h,q in ranges if h>a and j<a+len(heading)]
        segment([(j-a,h-a,q) for j,h,q in ranges],pid,'si_'+st,v,f'si:{i}@{a}',f)
    assert norm(clean(t))==norm(''.join(z['text'] for z in segments[n0:]))
    si_review.append(dict(index=i,paper=pid,label=x['label'],children=len(src),chunks=len(segments)-n0,local_match=all('check_local_alignment' not in z['flags'] for z in segments[n0:]),purpose=' '.join(starts.values()),status='evidence_only'))
assert sum(i=='G08' for i,t in si_method)==6 and sum(i=='G24' for i,t in si_method)==4,si_method

# Keep probable manuscript families together; the similarity test is only an indicator.
def ngrams(t):
    w=re.findall('[a-z]+',t.lower())
    return set(zip(*(w[i:] for i in range(14))))
grams=defaultdict(set)
for r in rows:
    for v in r['payload'].values():
        if isinstance(v,str):grams[r['group']].update(ngrams(v))
family={k:k for k in grams}
family_review=[]
held={'round:01'}
for k in sorted(grams):
    for other in sorted(grams):
        if not k.startswith('paper:') or not (other.startswith('draft:') or other.startswith('round:')):continue
        overlap=len(grams[k]&grams[other])
        if not overlap:continue
        status='check'
        if other.startswith('round:'):
            held.add(k);status='hold_family'
        elif overlap>=100:
            assert family[other]==other
            family[other]=k;status='group_conservatively'
        family_review.append(dict(paper=k,related=other,common_windows=overlap,handling=status))
for z in segments:
    if family[z['group']] in held:z['flags']=sorted(set(z['flags'])|{'hold_family'})

# Non-verbatim, task-limited guidance. Never use raw archive text as instructions.
card_refs=defaultdict(list)
def card(k,stage,sec,intent,guide,pattern,limit,refs,kind):
    refs=sorted(set(refs));assert refs and set(refs)<=ix.keys()
    assert not any(ix[q]['kb']=='K03' for q in refs)
    assert stage in {'draft_check','style','letter'}
    key=k+'-'+sha(js([kind,sec,intent]))[:14]
    record=dict(id=key,kb=k,stage=stage,section=sec,topic=intent,guide=guide,example=pattern,limit=limit,source_ids=refs,source_groups=sorted({ix[q]['group'] for q in refs}),origin=kind,review='assistant_derived',scope='local_only',allow_fact_transfer=False,allow_training=False,allow_export=False)
    record.update(version='1.0.0',source_family_ids=sorted({family[ix[q]['group']] for q in refs}),approved_by=None,approved_on=None,license_ref=None,expires_on=None,revoked=False,redaction_version='abstract-1',platforms=['local_dev'],allow_runtime=False)
    assert not (held & set(record['source_family_ids']))
    assert not (ngrams(guide+' '+pattern+' '+limit)&grams['round:01'])
    record['tokens']=tokens(' '.join((intent,guide,pattern,limit)))
    record['sha256']=sha(js(record))
    cards.append(record)
    for q in refs:card_refs[q].append(key)
for line in read(here/'rules.psv').strip().splitlines():
    refs,k,stage,sec,intent,guide,pattern,limit=line.split('|')
    card(k,stage,sec,intent,guide,pattern,limit,refs.split(),'revision_intent')
# Separate study-specific context and aggregate expression frequencies. One vote per eligible paper.
patterns=[]
for line in read(here/'patterns.psv').strip().splitlines():
    sec,fn,trigger,intent,pattern,limit=line.split('|')
    eligible={};hits={}
    for x in segments[:body_count]:
        if x['section']!=sec or x['flags']:continue
        pid=x['paper'];eligible[pid]=weights[pid]['weight']
        if re.search(r'(?<![a-z])'+re.escape(trigger)+r'(?![a-z])',x['text'],re.I):hits.setdefault(pid,x['parents'])
    accepted=len(hits)>=3
    patterns.append(dict(section=sec,function=fn,trigger=trigger,papers=' '.join(sorted(hits)),count=len(hits),eligible=len(eligible),coverage=round(sum(eligible[i] for i in hits)/sum(eligible.values()),4) if eligible else 0,used=accepted))
    if accepted:card('K07' if sec=='methods' else 'K01','style',sec,intent,'在等义表达中参考 '+trigger+' 的用法。',pattern,limit,[q for group in hits.values() for q in group],'paper_phrase')
for pid,mark,phrase,guide in [('G24','1. Experimental section Synthesis','Synthesis of [material]','合成小节可将目标材料置于标题。'),('G08','Characterization of the materials:','Characterization of [material]','表征与器件组装分别成段，按实际测试项目命名。')]:
    refs=si_heads[pid,mark]
    assert norm(mark) in norm(''.join(ix[q]['payload']['excerpt'] for q in refs))
    card('K07','style','methods','SI '+phrase,guide,phrase,'仅作局部小标题示范，不能据此生成操作或性能。',refs,'si_heading')
near=json.loads(read(audit/'near.json'))
near_explanations=['复合定语与物理量不是同一意图','公司标点与单位大小写分别处理','材料检验顺序与动名词分开','封装案例已合为一条规则','组装顺序与数值精度分开','选择依据与溶解条件联合核验','组分变化与限定温区分开','测量主体与对照温度分开','验证目标与变化方向分开','材料选择与阈值边界分开','观察用语与变量方向分开','公式及空格不作风格样本']
assert len(near)==len(near_explanations)
for m,note in zip(near,near_explanations):
    m['handling']=note;m['same_group']=ix[m['a']]['group']==ix[m['b']]['group']
for x in rows:
    i=x['id'];refs=card_refs[i];kind=x['kb'];flags=x['flags']
    if kind=='K03':action='regression_only'
    elif family[x['group']] in held:action='hold_family'
    elif refs:action='derived_only'
    elif 'history' in flags:action='history'
    elif 'administrative' in flags or i in ['S016','S117','S085','S089','S090','S093','S134','S138','S182']:action='excluded'
    elif kind in ('K02','K06') and i not in 'S002 S023'.split():action='layout_only'
    elif kind in ('K02','K06'):action='manual_review'
    else:action='evidence_only'
    decisions.append(dict(id=i,kb=kind,group=x['group'],action=action,reason=' '.join(flags) or action,cards=' '.join(refs),segments=len(trace[i]),fingerprint=x['fingerprint']))
revision=[]
for x in rows:
    if x['kb'] not in ['K02','K06']:continue
    i=x['id'];m=x['meta'];p=x['payload'];flags=x['flags']
    before,after=p.get('before',''),p.get('after','')
    typ='letter_note' if i.startswith('CL_') else next((k for k in ['intent_only','empty_pair','one_sided','same_text','embedded_cjk'] if k in flags),'two_sided')
    linked=[c for c in cards if i in c['source_ids']]
    stage=' '.join(sorted({c['stage'] for c in linked})) or 'none'
    revision.append(dict(id=i,record=m.get('record','N03'),paragraph=m.get('paragraph','P14'),category=m.get('intent','投稿信'),analysis=p.get('intent','测量局限与两极贡献'),view=typ,stage=stage,action=next(d['action'] for d in decisions if d['id']==i),function=' '.join(t['topic'] for t in linked),cards=' '.join(card_refs[i]),flags=' '.join(flags)))
assert len(revision)==190


review_notes={'S002':'and 改 or 会改变选择关系，需作者确认','S023':'增加 ion 涉及实际载流物种，需核对原模型','S005':'只提取句中举例，溶剂缩写不一致不进入示例','S014':'只提取面板列举层次','S067':'中文合并建议依赖原稿章节','S085':'CDesign 残余拼接，禁仿','S089':'关键词拼接，禁仿','S093':'实测数值变更，不作语言修订','S138':'变量排版位置不作词汇偏好','S177':'轴标签属于图形检查','S016':'仅空白变化','S117':'仅空白变化','S145':'含学生格式标记，不作平行句对'}
for row in revision:
    q=ix[row['id']];p=q['payload']
    flags=set(q['flags'])
    row['structural_candidate']=q['id'].startswith('S') and not flags.intersection({'intent_only','one_sided','empty_pair','same_text','embedded_cjk','administrative'})
    row['before_hash']=sha(p['before']) if p.get('before') else ''
    row['after_hash']=sha(p['after']) if p.get('after') else ''
    row['number_delta']='number_delta' in flags
    row['allow_parallel_pair']=False
    row['note']=review_notes.get(row['id'],{'derived_only':'只抽象修改意图，禁用原句','excluded':'事务、格式或原稿特定要求','layout_only':'图形或排版事项'}[row['action']] if row['action']!='manual_review' else '待复核')
assert sum(r['structural_candidate'] for r in revision)==90

def tally(xs):return dict(sorted(Counter(xs).items()))
regression=[x for x in rows if x['kb']=='K03']
assert {q for q in trace if trace[q]}=={x['id'] for x in rows if x['kb'] in ('K01','K07')}
assert len(set(x['uid'] for x in segments))==len(segments)
assert len({x['id'] for x in cards})==len(cards)
assert len(weights)==39 and len(si_files)==11
assert len(source)==228 and len(allsi)==249 and all(x['local_match'] for x in si_review)
for x in segments:
    x['family']=family[x['group']]
    x['eligible_phrase']=not x['flags'] and not x['section'].startswith('si_')
    x['version']='1.0.0'
    x['allow_training']=x['allow_export']=x['allow_fact_transfer']=False
    x['weight']=weights[x['paper']]['weight']
for d in decisions:
    d['family']=family[ix[d['id']]['group']]
    d['source']=ix[d['id']]['source']
    d['locator']=ix[d['id']]['locator']
for r in revision:
    r['analysis_author']='analyst'
    r['family']=family[ix[r['id']]['group']]
cards.sort(key=lambda x:x['id'])
dump(private/'segments.jsonl',segments)
dump(private/'papers.jsonl',list(weights.values()))
dump(private/'regression.jsonl',regression)
table(private/'sources.csv',decisions)
table(private/'revisions.csv',revision)
table(private/'editions.csv',edition_checks)
table(private/'similar.csv',near)
table(private/'families.csv',family_review)
table(private/'si.csv',si_review)
table(private/'phrases.csv',patterns)
table(private/'review.csv',[dict(uid=x['uid'],paper=x['paper'],section=x['section'],role=x['role'],tokens=x['tokens'],flags=' '.join(x['flags']),locator=x['locator']) for x in segments if x['flags']])
save(private/'si_originals.json',js(si_support))
dump(kb/'knowledge.jsonl',cards)
props={}
for k,v in cards[0].items():
    if k in ('kb','stage','origin','section'):props[k]={'enum':sorted({c[k] for c in cards})}
    elif isinstance(v,list):props[k]={'type':'array','items':{'type':'string'},'minItems':1,'uniqueItems':True}
    elif k in ('id','topic','guide','example','limit','sha256'):props[k]={'type':'string','minLength':1}
    elif k=='tokens':props[k]={'type':'integer','minimum':1}
    else:props[k]={'const':v}
props['id']['pattern']='^K0[12467]-[0-9a-f]{14}$'
props['sha256']['pattern']='^[0-9a-f]{64}$'
props['platforms']={'const':['local_dev']}
schema={'$schema':'https://json-schema.org/draft/2020-12/schema','title':'GEMScript Phase 2 local card 1.0.0','type':'object','properties':props,'required':sorted(props),'additionalProperties':False}
save(kb/'schema.json',json.dumps(schema,ensure_ascii=False,sort_keys=True,indent=2))
db=sqlite3.connect(kb/'knowledge.sqlite')
db.executescript("""
PRAGMA user_version=10000;
CREATE TABLE cards(id TEXT PRIMARY KEY, kb TEXT NOT NULL, stage TEXT NOT NULL, section TEXT NOT NULL,
    topic TEXT NOT NULL, tokens INTEGER NOT NULL, payload TEXT NOT NULL);
CREATE INDEX route ON cards(stage, section, kb);
CREATE TABLE provenance(id TEXT REFERENCES cards(id), source_id TEXT, family TEXT, PRIMARY KEY(id,source_id));
CREATE VIEW runtime AS SELECT * FROM cards WHERE 0;
""")
for stage in ('style','draft_check','letter'):
    db.execute(f"CREATE VIEW dev_{stage} AS SELECT * FROM cards WHERE stage='{stage}'")
for c in cards:
    db.execute('INSERT INTO cards VALUES (?,?,?,?,?,?,?)',(*(c[k] for k in ('id','kb','stage','section','topic','tokens')),js(c)))
    db.executemany('INSERT INTO provenance VALUES (?,?,?)',[(c['id'],q,family[ix[q]['group']]) for q in c['source_ids']])
db.commit();db.close()
stats=dict(phase1=manifest['snapshot'],release=release,documents=len(weights),chapters=len(source),si_documents=len(si_files),
    raw=len(rows),body=body_count,si=len(segments)-body_count,si_headings=len(si_method),segments=len(segments),
    sections=tally(x['section'] for x in segments),roles=tally(x['role'] for x in segments),flags=tally(f for x in segments for f in x['flags']),
    eligible_segments=sum(x['eligible_phrase'] for x in segments),eligible_papers=len({x['paper'] for x in segments if x['eligible_phrase']}),
    max_segment=max(x['tokens'] for x in segments),held=sorted(held),actions=tally(x['action'] for x in decisions),
    revisions=tally(r['action'] for r in revision if r['id'].startswith('S')),cards=len(cards),kb=tally(c['kb'] for c in cards),
    stages=tally(c['stage'] for c in cards),origins=tally(c['origin'] for c in cards),max_card=max(c['tokens'] for c in cards),
    marks=sum(len(x['meta'].get('marks',[])) for x in regression),regression=len(regression))
save(root/'stats.json',json.dumps(stats,ensure_ascii=False,indent=2,sort_keys=True))
files={f.relative_to(root).as_posix():sha(f.read_bytes()) for f in root.rglob('*') if f.is_file()}
meta=dict(version='1.0.0',release=release,files=files,inputs=inputs,cards={c['id']:c['sha256'] for c in cards},phase1=manifest['snapshot'])
save(root/'manifest.json',js(meta))
from verify import verify
verify(root)
target=snapshots/release
if target.exists():
    assert read(target/'manifest.json')==js(meta),'Same inputs produced different output'
    verify(target)
else:root.rename(target)
if stage_dir:stage_dir.cleanup()
with tempfile.NamedTemporaryFile(mode='w',dir=here,delete=False) as tmp:tmp.write(release+'\n')
os.replace(tmp.name,here/'CURRENT')
print('Verified',release,stats['kb'],stats['stages'])

