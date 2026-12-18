"""Phase 1 local read-only corpus audit. Run python -X utf8 audit.py. Requires tiktoken."""
from pathlib import Path as P
from collections import Counter,defaultdict
import csv,hashlib,json,re,unicodedata,os,zipfile,xml.etree.ElementTree as ET
import tiktoken
here=P(__file__).resolve().parent
os.chdir(here.parents[1])
out=here/'audit'
out.mkdir(exist_ok=True)
enc=tiktoken.get_encoding('o200k_base')
pub=P('../github/GEMScript/training')
c=P('写作语料'); rev=P('批改记录'); cal=P('待核验语料/强化训练第1版')
sources={}; stats={};units=[];risks=[];docs=[];links=[]
def h(b):return hashlib.sha256(b if isinstance(b,bytes) else b.encode()).hexdigest()
def rd(f):
 b=f.read_bytes();sources[f.as_posix()]=h(b);return b.decode('utf-8-sig').replace('\r\n','\n')
def norm(s):return re.sub(r'\s+','',unicodedata.normalize('NFC',s))
def obj(o):return json.dumps(o,ensure_ascii=False,sort_keys=True)
def save(name,data): (out/name).write_text(data,encoding='utf8')
def tab(name,rows):
 with (out/(name+'.csv')).open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def flag(i,t):risks.append(dict(id=i,reason=t))
def add(key,k,group,sec,src,locator,data,stage,flags=(),**meta):
 raw='\n'.join(data.values());digest=h(obj(data));f=list(flags)
 if re.search(r'[\w.+-]+@[\w.-]+\.[a-zA-Z]{2,}',raw):f.append('contact')
 if re.search(r'�|[\ue000-\uf8ff]|\b[Xx]{2,}\b|\[\s*\]',raw):f.append('placeholder_or_encoding')
 n=len(enc.encode_ordinary(raw))
 if n>450:f.append('long')
 if n<25:f.append('short')
 r=dict(id=key,version='1.0.0-draft.1',kb=k,group=group,section=sec,source=src.as_posix(),source_sha256=sources[src.as_posix()],locator=locator,payload=data,sha256=digest,tokens=n,candidate_stage=stage,flags=f,meta=meta)
 units.append(r);return r
def parts(text):
 for m in re.finditer(r'\S(?:.*?)(?=\n\s*\n|\Z)',text,re.S):
  a,b=m.span();s=text[a:b]
  if len(enc.encode_ordinary(s))<=450:yield a,b;continue
  start=a
  for q in re.finditer(r'(?<=[.!?])\s+(?=[A-Z])',s):
   end=a+q.end()
   if re.search(r'(?i)\b(fig|eq|et al|ref|vs|no)\.\s*$',text[start:end]):continue
   if len(enc.encode_ordinary(text[start:end]))>=260:yield start,end;start=end
  if start<b:yield start,b
papers=json.loads(rd(c/'已清洗.json'))
assert papers==json.loads(rd(c/'已纳入.json'))
weights={r[0]:r[1:] for r in list(csv.reader(rd(c/'论文权重.csv').splitlines()))[1:]}
file=c/'语料.jsonl';sections=[json.loads(x) for x in rd(file).splitlines()]
assert set(weights)==set(papers)=={x['id'] for x in sections}
assert len({d['doi'].lower() for d in papers.values()})==len(papers)
assert len({norm(d['title']).lower() for d in papers.values()})==len(papers)
assert len(set(d['hash'] for d in papers.values()))==len(papers)
stats['section_counts']=Counter(x['section'] for x in sections)
stats['edition']=Counter(d['version'] for d in papers.values())
seen=Counter()
for pid,d in papers.items():
 year,journal,jif,rank,wt,use=weights[pid]
 local=rd(c/'分篇'/f'{pid}.md');github=rd(pub/'data/papers'/f'{pid}.md')
 if norm(local)!=norm(github):flag(pid,'public_md_diff')
 originals=[p for p in (P('已分析文档库')/pid).iterdir() if p.name in ('main.pdf','inbox.pdf','inbox.docx') and h(p.read_bytes())==d['hash']]
 assert originals,pid
 sources[originals[0].as_posix()]=d['hash']
 meta=dict(paper=pid,doi=d['doi'].lower(),genre=d['type'],edition=d['version'],year=int(year),journal=journal,jif=float(jif) if re.fullmatch(r'[\d.]+',jif) else None,weight=float(wt),rank=rank,original_sha256=d['hash'])
 missing=[];cnt=0
 if 'M' not in d['tokens'] and d['type']=='研究':missing.append('Methods')
 if missing:flag(pid,'inspect_embedded_methods')
 for i,x in enumerate(sections,1):
  if x['id']!=pid:continue
  sec=x['section'];txt=x['text'];assert x['doi'].lower()==meta['doi'] and txt in local
  if norm(txt) not in norm(github):flag(pid,'public_section_diff:'+sec)
  spans=list(parts(txt));assert norm(''.join(txt[a:b] for a,b in spans))==norm(txt)
  for a,b in spans:
   val=txt[a:b];key=pid+':'+h(sec+val)[:16];seen[key]+=1
   flags=['history'] if float(wt)==0 else []
   if d['version']!='本地稿':flags.append('check_edition')
   add(key+':'+str(seen[key]),'K07' if sec=='Methods' else 'K01','paper:'+pid,sec,file,f'line={i};chars={a}:{b}',{'en':val},'style',flags,**meta)
   cnt+=1
 si=pub/'data/si'/f'{pid}.md'
 if si.exists():
  t=rd(si)
  if meta['doi'] not in t.lower():flag(pid,'si_doi_check')
  for a,b in parts(t):
   v=t[a:b]
   if v.startswith(('#','[论文 DOI]')):continue
   add(pid+':si:'+str(a),'K07','paper:'+pid,'SI',si,f'chars={a}:{b}',{'excerpt':v},'style',['si_excerpt'],**meta)
 docs.append(dict(id=pid,title=d['title'],doi=d['doi'],year=year,journal=journal,jif=jif,weight=wt,genre=d['type'],version=d['version'],sections=' '.join(d['tokens']),chunks=cnt,si=si.exists(),check=' '.join(missing)))
tab('papers',docs)
stats['papers']=len(docs);stats['si']=sum(x['si'] for x in docs)
stats['historical']=sum(float(x['weight'])==0 for x in docs)
stats['genre']=Counter(x['genre'] for x in docs)
stats['si_orphans']=sorted({f.stem for f in (pub/'data/si').glob('*.md')}-set(papers))

def blocks(s):return re.split(r'(?m)^## ',s)[1:]
def pair(s):
 vals=re.findall(r'(?ms)^\*\*(?:原文|改后)\*\*\s*\n(.*?)(?=\n\*\*|\Z)',s)
 return [re.sub(r'(?m)^> ?', '',v.replace('**','')).strip() for v in vals]
def key(b):
 m=re.search(r'\[([^\]]+)\].*? · (P\d+)',b);return m.groups()
signed=blocks(rd(rev/'署名修订.md'));solo={key(b):b for b in signed if '单人修改' in b.splitlines()[0]}
stats['signed']=len(signed);stats['joint_excluded']=len(signed)-len(solo)
letters=c/'投稿信';lt=letters/'改稿对照.md'
lp={key(b):b for b in blocks(rd(lt))}
lv=blocks(rd(letters/'版本汇编.md'))
stats['letters']=[len(re.findall(r'(?m)^\|\[',rd(letters/'索引.md'))),len(lv),len(lp),len(lp.keys()&solo.keys())]
stats['public_letters']=len(blocks(rd(pub/'data/letters.md')))
sfile=pub/'data/revisions.md';public={b[:4]:b for b in blocks(rd(sfile))}
mapping=re.findall(r'(?m)^\|(S\d+)\|\[(R\d+) (P\d+)\].*?\|([^|]+)\|(.+)\|$',rd(rev/'逐条分析.md'))
assert len(mapping)==len(public)==len(solo) and {(a,b) for _,a,b,_,_ in mapping}==set(solo)
stats['intent']=Counter(row[3] for row in mapping)
for sid,r,p,kind,note in mapping:
 path=rev/(r+'.md');archive=rd(path)
 part=re.search(r'(?ms)^### '+p+r' · .*?(?=^### |^## |\Z)',archive)
 assert part,(r,p)
 flags=[];letter=(r,p) in lp;u=public[sid];v=pair(u);w=pair(solo[r,p])
 student_ops=re.findall('(?m)^- (.*?) · 学生 ·',part[0])
 if 'ge老师' not in part[0] or set(student_ops)-{'字符格式'}:flags.append('check_author')
 elif student_ops:flags.append('student_format_only')
 if len(v)!=2:flags.append('intent_only')
 elif list(map(norm,v))!=list(map(norm,w)):flags.append('check_public_pair')
 if kind not in u.splitlines()[0]:flags.append('label_mismatch')
 if kind=='排版与事务':flags.append('administrative')
 if len(v)==2:
  if not any(v):flags.append('empty_pair')
  elif not all(v):flags.append('one_sided')
  elif norm(v[0])==norm(v[1]):flags.append('same_text')
  if re.search('[一-鿿]',v[0]+v[1]):flags.append('embedded_cjk')
  if re.findall(r'\d+(?:\.\d+)?',v[0])!=re.findall(r'\d+(?:\.\d+)?',v[1]):flags.append('number_delta')
 payload={'intent':note}
 if len(v)==2:payload.update(before=v[0],after=v[1])
 origin=re.search(r'路径 \x60([^/\\\x60]+)',archive)
 family=h(origin[1] if origin else r)[:12]
 add(sid,'K06' if letter else 'K02','draft:'+family,'letter' if letter else 'unknown',sfile,sid,payload,'letter' if letter else ('draft_check' if kind=='证据与条件' else 'style'),flags,record=r,paragraph=p,intent=kind,editor='ge老师',intent_author='analyst',local_sha256=sources[path.as_posix()])
 links.append(dict(id=sid,record=r,paragraph=p,category=kind,kb=units[-1]['kb'],family=family,flags=' '.join(units[-1]['flags'])))
tab('revisions',links)
for r,p in lp.keys()-solo.keys():
 v=pair(lp[r,p]);assert len(v)==2
 add(r+':'+p,'K06','paper:N03' if 'N03' in r else 'draft:'+r,'letter',lt,r+':'+p,dict(zip(('before','after'),v)),'letter',['privacy_review'],editor='ge老师')
stats['revision_flags']=Counter(f for t in links for f in t['flags'].split())
calfile=cal/'强化训练语料.md'
md=rd(calfile);rr=rd(cal/'修订记录.md')
doc=P('未参与训练/强化训练语料(1).docx')
if not doc.exists():doc=next(f for f in P('已分析文档库').rglob('*.docx') if h(f.read_bytes())=='03888282663db647a0dc4bca768a8786613c3c9de7ec56fc47dfe49ca2c50c36')
sources[doc.as_posix()]=h(doc.read_bytes())
def text(el,mode):
 if (mode,el.tag) in [('old','ins'),('new','del')]:return ''
 if el.tag in ['t','delText']:return el.text or ''
 s=''.join(text(t,mode) for t in el);v=el.find('rPr/vertAlign')
 if v is not None and s:
  tag='sup' if 'superscript' in v.attrib.values() else 'sub'
  s=f'<{tag}>{s}</{tag}>'
 return s
nodes=ET.fromstring(zipfile.ZipFile(doc).read('word/document.xml'))
for el in nodes.iter():el.tag=el.tag.split('}')[-1]
pp=list(nodes.iter('p'));marks=[];raw=md.split('### 段落 ')[1:]
for n,k in enumerate([12,19,27,34,41,48,56],1):
 b=raw[n-1].split('\n## ')[0].strip()
 vals=[v.split('\n',1)[1].strip() for v in b.split('#### ')[1:]]
 before=text(pp[k+6],'old').strip();after=text(pp[k+6],'new').strip()
 assert vals==[text(pp[k+2],'new').strip(),text(pp[k+4],'new').strip(),before]+([after] if before!=after else [])
 for e in pp[k+6].iter():
  if e.tag in ('ins','del'):
   assert 'Xiang Ge' in e.attrib.values()
   marks.append((f'{n:02}', '插入' if e.tag=='ins' else '删除',text(e,'both')))
 add(f'R1-P{n:02}','K03','round:01','Abstract' if n<=2 else 'Conclusion' if n==7 else 'Methods',calfile,f'{n:02}',dict(zip(('zh','draft','ai_final','teacher'),vals)),'regression',['calibration_only'],teacher_changed=before!=after,original_sha256=sources[doc.as_posix()])
assert len(raw)==7 and len(marks)==sum(t.tag in ('ins','del') for t in nodes.iter())==65
assert [(int(j),k,json.loads(t)) for j,k,t in re.findall(r'(?m)^(\d{3}) (插入|删除) (".*")$',rr)]==[(i,k,t) for i,(_,k,t) in enumerate(marks,1)]
analysis=c/'强化训练/第1版/修订分析.csv'
rows=list(csv.reader(rd(analysis).splitlines()))[1:];groups=defaultdict(list)
assert len(rows)==len(marks)
for i,row in enumerate(rows,1):
 assert row[:4]==[f'{i:03}',*marks[i-1]]
 groups[row[4]].append(row)
for g,rs in groups.items():
 assert len({r[1] for r in rs})==1
 add('R1-G'+rs[0][0],'K03','round:01',next(t['section'] for t in units if t['id']=='R1-P'+rs[0][1]),analysis,g,{'analysis':'\n'.join(r[8] for r in rs)},'regression',['analyst_only'],parent='R1-P'+rs[0][1],marks=[r[0] for r in rs])
stats['round']=[len(raw),len(groups),len(marks),Counter(x[1] for x in marks)]
for name,path in [('强化训练语料.md',calfile),('修订记录.md',cal/'修订记录.md'),('修订分析.csv',analysis)]:
 if norm(rd(path))!=norm(rd(pub/'calibration/round-01'/name)):flag(name,'local_public_diff')


# Inventory is not a retrieval allowlist. Keep exact text locally.
stats['letter_versions']=len({h(norm(b.partition('\n')[2])) for b in lv})
stats['weight_check']=norm(rd(c/'论文权重.csv'))==norm(rd(pub/'论文权重.csv'))
stats['main_chunks']=sum(d['chunks'] for d in docs)
stats['si_units']=sum(t['section']=='SI' for t in units)
stats['paper_public_files']=len(list((pub/'data/papers').glob('*.md')))
stats['rev_families']=len({a['family'] for a in links})
stats['kb']=Counter(u['kb'] for u in units)
stats['independent_records']=len({x['record'] for x in links})
stats['checked_pairs']=sum(not set(x['flags'].split())&{'intent_only','one_sided','empty_pair','same_text','embedded_cjk','check_public_pair','check_author','administrative'} for x in links)
stats['flags']=Counter(f for x in units for f in x['flags'])
stats['units']=len(units)
rules={'self_discharge':r'self[\s‐‑–-]?discharg','supercapacitor':r'supercapacitor|double.layer capacitor','recycling':r'recycl|leach|stripping|spent cathode','hydrogel':r'hydrogel|gel electrolyte','zinc':r'zinc.ion|Zn.ion','printing':r'print(ed|ing)|interdigital','ldh':r'layered double hydroxide|\bLDHs?\b','electrolyte':r'electrolyte'}
clusters=defaultdict(list);shingles={};pairs=[];summary=[]
for u in units:
 raw='\n'.join(u['payload'].values())
 u['topic_hints']=[k for k,v in rules.items() if re.search(v,raw,re.I)]
 u['language']='mixed' if re.search('[一-鿿]',raw) and re.search('[a-zA-Z]',raw) else 'zh' if re.search('[一-鿿]',raw) else 'en_or_symbols'
 u.update(allowed_stages=[],allow_fact_transfer=False,allow_export=False,allow_training=False,rights='pending_review',split='regression' if u['kb']=='K03' else 'unassigned')
 txt=norm(raw)
 clusters[h(txt)].append(u)
 if 'before' in u['payload'] and 'after' in u['payload']:
  a=set(re.findall(r'[a-z0-9]+',u['payload']['before'].lower()))
  if len(a)>18:
   for other,b in shingles.items():
    j=len(a&b)/len(a|b)
    if j>=.80:pairs.append(dict(a=u['id'],b=other,jaccard=round(j,4)))
   shingles[u['id']]=a
for same in clusters.values():
 if len(same)>1:
  for u in same:u['flags'].append('duplicate')
for x in pairs:
 for u in units:
  if u['id'] in (x['a'],x['b']) and 'near_revision' not in u['flags']:u['flags'].append('near_revision')
for u in units:
 for f in u['flags']:flag(u['id'],f)
 u['status']='archive' if 'history' in u['flags'] else 'regression' if u['kb']=='K03' else 'quarantine' if u['flags'] else 'pending'
 u['fingerprint']=h(obj({k:v for k,v in u.items() if k not in ['source_sha256','locator']}))
 summary.append({k:u[k] for k in ['id','kb','group','section','tokens','candidate_stage','status','sha256','source','locator']}|dict(flags=' '.join(u['flags']),topics=' '.join(u['topic_hints'])))
stats['duplicates']=sum(len(v)-1 for v in clusters.values())
stats['near_revision']=len(pairs)
stats['topic_hints']=Counter(t for u in units for t in u['topic_hints'])
stats['status']=Counter(u['status'] for u in units)
stats['risk_totals']=Counter(i['reason'] for i in risks)
stats['sizes']={}
for k in stats['kb']:
 ns=sorted(u['tokens'] for u in units if u['kb']==k)
 stats['sizes'][k]=[len(ns),ns[len(ns)//2],ns[int(len(ns)*.95)],max(ns),sum(ns)]
assert len({u['id'] for u in units})==len(units)
assert len(groups)==16 and all(t['meta'].get('parent') in {u['id'] for u in units} for t in units if 'parent' in t['meta'])
assert all(h(obj(x['payload']))==x['sha256'] and x['source_sha256']==sources[x['source']] for x in units)
tab('units',summary);tab('review',risks)
save('near.json',obj(pairs))
save('inventory.jsonl',''.join(obj(u)+'\n' for u in units))
types={str:'string',int:'integer',bool:'boolean',dict:'object',list:'array'}
properties={k:{'type':types[type(v)]} for k,v in units[0].items()}
for k in ['allow_fact_transfer','allow_export','allow_training','allowed_stages','version','rights']:properties[k]['const']=units[0][k]
for k in ['sha256','source_sha256','fingerprint']:properties[k]['pattern']='^[a-f0-9]{64}$'
for k in ['kb','candidate_stage','split','status','language']:properties[k]['enum']=sorted({x[k] for x in units})
properties['payload'].update(minProperties=1,additionalProperties={'type':'string'})
for k in ['flags','topic_hints']:properties[k]['items']={'type':'string'}
schema={'$schema':'https://json-schema.org/draft/2020-12/schema','title':'GEMScript audit record v1.0.0-draft.1','type':'object','required':list(properties),'additionalProperties':False,'properties':properties}
for x in units:
 assert x.keys()==properties.keys()
 for k,p in properties.items():
  assert types[type(x[k])]==p['type'] and x[k]==p.get('const',x[k]) and x[k] in p.get('enum',[x[k]])
  if 'pattern' in p:assert re.fullmatch(p['pattern'],x[k])
 assert all(isinstance(t,str) for t in [*x['payload'].values(),*x['topic_hints'],*x['flags']])
save('schema.json',json.dumps(schema,ensure_ascii=False,indent=2))
save('stats.json',json.dumps(stats,ensure_ascii=False,indent=2))
save('sources.json',json.dumps(sources,ensure_ascii=False,indent=2,sort_keys=True))
manifest={u['id']:u['fingerprint'] for u in units}
snapshot=h(obj(manifest));save('manifest.json',obj(dict(snapshot=snapshot,rows=manifest,script=h(P(__file__).read_bytes()),sources=h(obj(sources)))))
print(snapshot,len(units),stats['status'])

si_groups=[]
for pid in papers:
 rows=[u for u in units if u['section']=='SI' and u['group']=='paper:'+pid]
 if not rows:continue
 src=rd(P(rows[0]['source']))
 groups=[]
 for x in rows:
  s=x['payload']['excerpt']
  match=re.match(r'(?i)^(?:fig(?:ure)?\.?|table|scheme|section|note|equation)\s*S\s*\d+[a-z]?\b',s)
  if not groups or match or src[int(groups[-1][1][-1]["locator"].split(":")[1]):int(x["locator"][6:].split(":")[0])].strip():groups.append([match[0] if match else 'unlabeled',[]])
  groups[-1][1].append(x)
 for label,grp in groups:
  a=int(grp[0]['locator'][6:].split(':')[0]);b=int(grp[-1]['locator'].split(':')[1])
  cleaned=' '.join(x['payload']['excerpt'].strip() for x in grp)
  assert re.sub(r"\s+","",src[a:b])==re.sub(r"\s+","",cleaned),(pid,a,b)
  si_groups.append(dict(paper=pid,label=label,source=grp[0]['source'],range=[a,b],children=[x['id'] for x in grp],text=cleaned,tokens=len(enc.encode_ordinary(cleaned)),status='quarantine',allow_export=False))
assert sum(len(x['children']) for x in si_groups)==stats['si_units']
save('si_trial.jsonl',''.join(obj(x)+'\n' for x in si_groups))
print('si trial',len(si_groups),Counter('short' if x['tokens']<25 else 'long' if x['tokens']>450 else 'middle' for x in si_groups))

