from pathlib import Path as P
import re,hashlib,csv,collections,json,zipfile,xml.etree.ElementTree as ET
base=P(__file__).resolve().parents[3]
out=P(__file__).resolve().parent
import zipfile,xml.etree.ElementTree as ET,re,json,hashlib,collections,csv
root=base/P('待核验语料/强化训练第1版')
src=base/P('未参与训练/强化训练语料(1).docx')
md=(root/'强化训练语料.md').read_text('utf8')
rev=(root/'修订记录.md').read_text('utf8')
nodes=ET.fromstring(zipfile.ZipFile(src).read('word/document.xml'))
for el in nodes.iter(): el.tag=el.tag.split('}')[-1]
pp=list(nodes.iter('p'))

sha=hashlib.sha256(src.read_bytes()).hexdigest()
assert sha=='03888282663db647a0dc4bca768a8786613c3c9de7ec56fc47dfe49ca2c50c36'
def text(el,mode):
 if (mode,el.tag) in [('old','ins'),('new','del')]:return ''
 if el.tag in ['t','delText']:return el.text or ''
 s=''.join(text(t,mode) for t in el)
 v=el.find('rPr/vertAlign')
 if v is not None and s:
  tag='sup' if 'superscript' in v.attrib.values() else 'sub'
  s=f'<{tag}>{s}</{tag}>'
 return s
marks=[]
blocks=md.split('### 段落 ')[1:]
assert len(blocks)==7
for n,k in enumerate([12,19,27,34,41,48,56],1):
 block=blocks[n-1].split('\n## ')[0].strip()
 values=[v.split('\n',1)[1].strip() for v in block.split('#### ')[1:]]
 before=text(pp[k+6],'old').strip();after=text(pp[k+6],'new').strip()
 assert values==[text(pp[k+2],'new').strip(),text(pp[k+4],'new').strip(),before]+([after] if before!=after else []),n
 for e in pp[k+6].iter():
  if e.tag in ['ins','del']:
   assert 'Xiang Ge' in e.attrib.values()
   marks.append((n,'插入' if e.tag=='ins' else '删除',text(e,'both')))
assert len(marks)==sum(t.tag in ('ins','del') for t in nodes.iter())==65
rows=re.findall(r'(?m)^(\d{3}) (插入|删除) (".*")$',rev)
assert [(j,k,t) for j,(_,k,t) in enumerate(marks,1)]==[(int(j),k,json.loads(t)) for j,k,t in rows]
assert collections.Counter(n for n,_,_ in marks)=={1:21,2:23,7:21}
assert sum(k=='插入' for _,k,_ in marks)==36
print('Word/Markdown matched: 7 groups, 3 revised, 36 insertions, 29 deletions.')
weights={r[0]:float(r[5]) for r in list(csv.reader((base/'写作语料/论文权重.csv').open(encoding='utf-8-sig')))[1:]}
corpus=[json.loads(s) for s in (base/'写作语料/语料.jsonl').read_text('utf8').splitlines()]
def lookup(section,expr):
 pool={r['id']:r['text'] for r in corpus if r['genre']=='研究' and r['section']==section and weights[r['id']]>0}
 hits=[k for k,v in pool.items() if re.search(expr,v,re.I)]
 return len(pool),len(hits),sum(weights[k] for k in hits)/sum(weights[k] for k in pool),hits
patterns={'Abstract':['Therefore,','based on','building on','our previously reported','highly efficient','highly-efficient','metal elements','prolonged','extended','which','significant','herein, we report'], 'Conclusion':['based on','which','noteworthy','notably','functions as','acts as',r'\d(?:\.\d+)?\s*%']}
with (out/'历史语料对照.csv').open('w',encoding='utf-8-sig',newline='') as h:
 w=csv.writer(h);w.writerow(['章节','匹配式（不区分大小写）','论文总数','命中篇数','加权覆盖率','编号'])
 for section,words in patterns.items():
  for word in words:
   pat=r'(?<![a-z])'+word+r'(?![a-z])'
   total,m,rate,hits=lookup(section,pat)
   print(section,word,m,total,f'{rate:.1%}')
   w.writerow([section,pat,total,m,f'{rate:.1%}',' '.join(hits)])
details=(out/'逐条分析.md').read_text('utf8')
index=list(csv.reader((out/'修订分析.csv').open(encoding='utf-8-sig')))[1:]
assert len(index)==65
for j,(n,kind,v) in enumerate(marks,1):
 line=index[j-1]
 assert line[:4]==[f'{j:03}',f'{n:02}',kind,v]
 assert line[-1] in details and f'|{j:03}|' in details
print('Cross-checked 65 analyses with source including whitespace.')
report=(out/'分析报告.md').read_text('utf8')
cases=(out/'回归样例.md').read_text('utf8')
examples=re.findall(r'(?m)^> (.+)$',report)
assert len(examples)==4
sample=dict(re.findall(r'(?m)^\|(T\d+)\|[^|]+\|([^|]+)\|',cases))
assert len(sample)==14
def check(s,yes,no=()):
 for word in yes:assert word in s,word
 for word in no:assert word not in s,word
check(sample['T01'],['sole leaching agent'],['our','reported','only component'])
check(sample['T02'],['Our previously reported','sole leaching agent'])
check(sample['T03'],['second leaching agent','alongside A'],['forming A'])
check(sample['T04'],['designed to act as an H⁺ pump','unverified'],['functions as'])
check(sample['T05'],['transferred protons'],['principle'])
check(sample['T06'],['acid','for pH adjustment'],['base','acid-free'])
check(sample['T07'],['low energy consumption','high efficiency'],['highly-'])
check(sample['T08'],['strong inorganic acids','strong reducing agents'])
check(sample['T09'],['approaches zero'],['equals'])
check(sample['T10'],['At 70 °C','within 18 min. Under the optimal conditions','93.3%'],['80 °C','20 h'])
check(sample['T11'],['pH','both sides'],['concentration','P204','principle'])
check(sample['T12'],['may facilitate'],['saved'])
check(sample['T13'],['substantial'],['statistically'])
check(sample['T14'],['difficult to apply'],['to be applied'])
a,b,c,short=examples
old=[g.split('（人工修订前）')[1].split('####')[0] for g in blocks if 'ge老师修订后' in g]
check(a,['strong reducing agents','could'],['corrosive','consumes','rapid development'])
check(b,['sole leaching agent','second leaching agent','both stripping and precipitation','approaches zero','80 °C','93.3% within 20 h','pH adjustment'],['our previously','andVC','highly-efficient'])
check(c,[sample['T10'],'acted as an H⁺ pump','external acid addition','pH','synergistically'],['P204','Chatelier','80 °C','20 h','saved chemicals','concentration'])
check(short,['extractant','proton transfer'],['93.3%','70 °C','18 min'])
assert 'strong reducing agents' not in old[0] and 'low-energy,' in old[1] and 'Chatelier' in old[2]
for raw,edited in zip(old,examples):
 def numbers(s):return sorted(re.findall(r'(?<![A-Za-z])\d+(?:\.\d+)?(?:%| °C| min| h)',s))
 assert numbers(raw)==numbers(edited)
for n,words in [(3,['99%','0.1 g','60 °C','12 h','[15]']),(4,['10.67 g','0.99','8.41 g','[23]']),(5,['3:7','30 mL','70 mL']),(6,['0.3 M','two 100 mL portions'])]:
 check(blocks[n-1].split('#### 最终英文')[1],words)
skill=base/'ge-lab-writing'
guide=(base/'跨平台写作指南.md').read_text('utf8')
for p in skill.rglob('*.md'):
 s=p.read_text('utf8').strip()
 formatted=re.sub(r'\[([^\]]+)\]\((?:references/)?([\w-]+\.md)\)',r'\1（见 \2）',s)
 assert formatted in guide,p
for p in [*skill.rglob('*.md'),*out.glob('*.md')]:
 for link in re.findall(r'\]\(([^)]+)\)',p.read_text('utf8')):
  if not link.startswith('http'):assert (p.parent/link.split('#')[0]).exists(),link
print('Static checks passed: 14 sample answers, 3 full rewrites, 1 condensed variant, 4 controls, guide and links.')
