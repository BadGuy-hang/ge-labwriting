import json,re,hashlib,statistics as st
from pathlib import Path
from collections import Counter,defaultdict
from difflib import SequenceMatcher
import os
os.chdir(Path(__file__).parent)
def read(name):
 p=next(Path().glob('pararev_'+name+'*.jsonl'))
 h=hashlib.sha256(p.read_bytes()).hexdigest()
 print(p,h)
 assert h==('bd5a078c2b544c9a53c0c2b3f22fe8d2c089d156682def9abd094b0f6b13f1ac' if name=='full' else '163a9f5d4492146c6fb4fb5d800d9df1d8e7d71c25f67007e1f04ee4bd085dc9')
 for l in p.open(encoding='utf8'):yield json.loads(l)
def pair(x):return tuple(' '.join(x[k].split()) for k in ['parag_1','parag_2'])
def ids(x):return {x['id_source'],x['id_target']}
def put(f,x):f.write(json.dumps(x,ensure_ascii=False)+'\n')
def matches(s,p):return re.findall(p,s.lower())
def flags(a,b):
 f=[]
 if a==b:f.append('same')
 if min(len(a.split()),len(b.split()))<35:f.append('short')
 if max(len(a.split()),len(b.split()))>300:f.append('long')
 for k,p in [('numbers',r'[+−-]?\d+(?:\.\d+)?%?'),('scope',r'\b(?:not|never|no|only|without|may|might|could|must|all|cannot|always|possibly|suggests?|proves?)\b'),('refs',r'\b(?:table|fig(?:ure)?|section|appendix|et al)\b')]:
  if matches(a,p)!=matches(b,p):f.append(k)
 if re.search(r'[�ˆ∑∈≤≥=\\]|https?://|[a-z]- [a-z]',a+b):f.append('noise_math')
 if abs(len(b.split())/max(1,len(a.split()))-1)>.15:f.append('length')
 return f
m=list(read('manual'))
C=Counter();D=defaultdict(list);L=Counter()
with open('manual_eval.jsonl','w',encoding='utf8') as out:
 for x in m:
  a,b=pair(x);v=[x[k] for k in ('annot_1','annot_2') if k in x]
  z=[set(t['annotation']) for t in v];u=set.union(*z)
  L.update(t for s in z for t in s)
  C['double']+=len(z)==2
  C['agree']+=len(z)==2 and z[0]==z[1]
  C['overlap']+=len(z)==2 and bool(z[0]&z[1])
  ins=[t['instruction'].strip() for t in v if t['instruction'].strip()]
  C['instructions']+=len(ins);C['with_instruction']+=bool(ins)
  for t in u:D[t].append((len(b.split())/len(a.split())-1,'numbers' in flags(a,b)))
  put(out,dict(id=x['id_paragraph'],source=a,target=b,annotations=v,flags=flags(a,b)))
print(len(m),C,L)
for t,d in D.items():print(t,len(d),round(st.median(i for i,j in d)*100,1),sum(j for i,j in d))

# Group both versions and repeated text before splitting.
parent={}
def root(i):
 parent.setdefault(i,i)
 while parent[i]!=i:
  parent[i]=parent[parent[i]];i=parent[i]
 return i
def link(i,j):
 i,j=root(i),root(j)
 parent[max(i,j)]=min(i,j)
def digest(a):return hashlib.sha256(a.encode()).hexdigest()
def key(a):return digest(re.sub(r'\W+','',a.casefold()))
rows=[];owner={};mid={x['id_paragraph'] for x in m}
for x in [*m]:
 link(x['id_source'],x['id_target'])
 for a in pair(x):owner[key(a)]=x['id_source']
for x in read('full'):
 a,b=pair(x);s=x['id_source'];t=x['id_target'];link(s,t)
 for line in (a,b):
  if line:link(s,owner.setdefault(key(line),s))
 rows.append((s,t,x['id_paragraph'],a,b))
held={root(x['id_source']) for x in m}
def split(g):return 'test' if g in held else ('dev' if int(digest(g)[:8],16)%10==0 else 'train')
seen=set();counts=Counter();splits=Counter();risks=Counter();reps=Counter();topics=Counter()
def assess(a,b):
 f=flags(a,b)
 if not a or not b:f.append('empty')
 if re.findall(r'\b[A-Z][A-Z\d-]+\b',a)!=re.findall(r'\b[A-Z][A-Z\d-]+\b',b):f.append('abbr')
 if re.findall(r'[%±°µμ−<>]',a)!=re.findall(r'[%±°µμ−<>]',b):f.append('symbol')
 if len(re.findall('[a-zA-Z]',a))<.65*len(a):f.append('nonprose')
 if re.search(r'[\uFFFD]|(?:\w\s){5}|\b(?:figure|table) \d+\s*:',a+' '+b,re.I):f.append('layout')
 return f
def edit(a,b):return SequenceMatcher(None,a.split(),b.split(),autojunk=False)
def score(a,b):
 f=assess(a,b)
 if not f and edit(a,b).ratio()<.80:f.append('rewrite')
 return f
def topic(a):
 return bool(re.search(r'\b(?:batter(?:y|ies)|electrochem\w*|electrodes?|electrolytes?|supercapacitors?|lithium|cathodes?|anodes?|capacitan\w*|energy storage|leaching)\b',a,re.I))
samples=defaultdict(list);aud=[];n=Counter()
for x in m:
 a,b=pair(x);u=set.union(*(set(x[k]['annotation']) for k in ('annot_1','annot_2') if k in x))
 n['all']+=1
 if not score(a,b):
  n['pass']+=1
  if u & {'Unusable','Development','Content_addition','Content_deletion','Content_substitution'}:n['risk']+=1
  else:n['other']+=1
with open('index.jsonl','w',encoding='utf8') as log,open('review_pool.jsonl','w',encoding='utf8') as pool:
 for i,(s,t,p,a,b) in enumerate(rows,1):
  g=root(s);part=split(g);splits[part]+=1;f=score(a,b);risks.update(f)
  if topic(a+' '+b):topics['raw']+=1
  if (a,b) in seen:status='duplicate'
  elif 'same' in f or 'empty' in f:status='invalid'
  elif part=='test':status='held'
  elif f:status='quarantine'
  else:status='candidate'
  seen.add((a,b));counts[status]+=1
  obj=dict(line=i,id=p,group=g,split=part,status=status,flags=f,manual=p in mid)
  put(log,obj)
  if status!='candidate':continue
  obj.update(source=a,target=b,task='en_revision',approved=False,license='CC-BY-NC-SA-4.0',origin='taln-ls2n/pararev')
  put(pool,obj);counts['pool_'+part]+=1
  if topic(a+' '+b):topics['pool']+=1
  if part=='train':
   samples['random'].append((digest(p),obj))
   if topic(a+' '+b):samples['domain'].append((digest(p),obj))
   A=a.split();B=b.split()
   for op,l,r,j,k in edit(a,b).get_opcodes():
    if op=='replace' and max(r-l,k-j)<=3:reps[' '.join(A[l:r])+' → '+' '.join(B[j:k])]+=1
with open('review.md','w',encoding='utf8') as out:
 print('# 训练候选人工核验\n\n固定哈希抽样 20 组，另列领域关键词命中项，可能重复。核查事实、因果、术语、数字及可读性。默认均未批准。',file=out)
 for name,items in samples.items():
  for _,o in sorted(items,key=lambda q:q[0])[:20]:
   print('\n##',name,o['id'],'\n\n',o['source'],'\n\n',o['target'],'\n\n- [ ] 通过\\n'.replace('\\n','\n'),file=out)
stats=dict(total=len(rows),sources=len(set(r[0] for r in rows)),matched=len(mid&{r[2] for r in rows}),groups=Counter(split(g) for g in set(root(r[0]) for r in rows)),counts=counts,splits=splits,risks=risks,topics=topics,manual_gate=n,edits=reps.most_common(40))
print(str(stats).split("'edits'")[0])
Path('stats.json').write_text(json.dumps(stats,indent=2,ensure_ascii=False),encoding='utf8')

