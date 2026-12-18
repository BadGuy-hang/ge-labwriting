"""Run from the project desktop layout. Checks saved drafts, never invokes a model."""
from pathlib import Path as P
import sys,zipfile,re,subprocess,json,hashlib
from collections import Counter
import tiktoken
work=P(__file__).resolve().parent
repo=work.parents[3]/'github/GEMScript'
source=repo/'training/calibration/round-01'
old=repo/'dist/1.1.1/GEMScript-Skill-v1.1.1.zip'
stage=work/'ge-lab-writing'
def read(p):return p.read_text(encoding='utf-8-sig')
subprocess.run([sys.executable,'-X','utf8',str(source/'check.py')],check=True)
enc=tiktoken.get_encoding('o200k_base')
def count(s):return len(enc.encode(s.replace('\r\n','\n')))
with zipfile.ZipFile(old) as z:
 before={P(n).stem:count(z.read(n).decode()) for n in z.namelist() if n.startswith('ge-lab-writing/') and n.endswith('.md')}
after={p.stem:count(read(p)) for p in stage.rglob('*.md')}
links=[]
for p in stage.rglob('*.md'):
 for href in re.findall(r'\]\(([^)]+)\)',read(p)):
  if '://' not in href:
   assert (p.parent/href).is_file(),href
   links.append(P(href).stem)
assert set(after)-{'SKILL'}==set(links)
base='SKILL workflow ge-style english-patterns weighted'
routes={'语法校对':'SKILL','期刊格式':'SKILL journal','投稿信':'SKILL cover-letter','摘要含增强':'SKILL workflow abstract enhancement style','实验':'SKILL workflow methods style','结论含增强':'SKILL workflow conclusion enhancement style','结果仅初版':'SKILL workflow results','讨论含增强':'SKILL workflow results enhancement style','图注':'SKILL workflow caption style','复杂讨论加句型和权重':'SKILL workflow results enhancement style english-patterns weighted'}
def cost(table,route):return sum(table[k] for k in set(route.split()))
print('baseline',before,cost(before,base))
print('current',after)
for k,v in routes.items():print(k,cost(after,v),v)
assert cost(after,'SKILL')<1200 and max(cost(after,v) for v in routes.values())<=5000
raw=read(source/'强化训练语料.md')
inputs=re.findall(r'#### 中文整理稿\s+([^\n]+)',raw)
cases=re.split(r'(?m)^## \d\d · ',read(work/'七段对照.md'))[1:]
assert len(cases)==7
rules=[
['LiPF₆','irreversible','strong inorganic acids','strong reducing agents','direct regeneration','purity','!vehicle|demand|neither route'],
['sole leaching agent','Le Chatelier','designed.*H⁺ pump','net H⁺ consumption (?:approach(?:ing|ed)|close to) zero','acid or base','oxalic acid.*stripping and precipitating','nonselective','!our previous|previously reported|acid-free'],
['99%','0.1 g','60 °C','12 h','vacuum oven','surface',r'\[15\]'],
['>99%','0.3 M','0 to 0.4 M','five','each','two 100 mL','8.41 g','0.99','immediately before use',r'\[15\].*\[24\].*\[23\]'],
['P204.*sulfonated kerosene.*3:7','30 mL.*70 mL','graduated cylinder','room temperature','clear.*stable',r'\[15–25\]'],
['OA','>99%','stripping and precipitating','0.3 M','200 mL','250 mL','two 100 mL','room temperature',r'\[15\]',r'!\d+([.]\d+)? g\b'],
['activation energy','VC reduced high-valent cobalt','MA provided mild acidity','complexed cobalt ions','additional acid','pH','nonselective','!Chatelier|80 °C|20 h|P204|acid-free']]
def numbers(s):return Counter(re.findall(r'[0-9]+(?:\.[0-9]+)?',s))
def check(i,t):
 for rule in rules[i]:
  assert bool(re.search(rule.lstrip('!'),t,re.I))!=rule.startswith('!'),(i+1,rule)
 if i in (1,6):
  sentence=next(q for q in t.split('. ') if '93.3%' in q)
  if i==1:assert '80 °C' in sentence and 'within 20 h' in sentence
  else:assert 'optimal' in sentence and '70 °C' not in sentence and '18 min' not in sentence and 'within 18 min' in t and '70 °C' in t
for i,c in enumerate(cases):
 assert inputs[i] in c
 vals=re.findall(r'### 1\.1\.[12] (?:初版|终稿)\s+([^\n]+)',c)
 assert len(vals)==4
 for t in vals:check(i,t)
 for a,b in [(vals[0],vals[1]),(vals[2],vals[3])]:
  assert numbers(a)==numbers(b),(i,numbers(a),numbers(b))
  assert re.findall(r'<sup>.*?</sup>',a)==re.findall(r'<sup>.*?</sup>',b)
print('7 x 4 saved texts passed, checks per set:',sum(map(len,rules))+2)
hist=re.findall(r'#### 初版英文\s+([^\n]+)',raw)
assert 'vehicle' in hist[0] and 'Chatelier' in hist[6]
ids=re.findall(r'(?m)^\|(T\d+)\|',read(source/'回归样例.md'))
t=read(work/'检查点.txt').splitlines()
assert [q.split('|')[0] for q in t]==ids
for q in t:
 key,text,must,avoid=q.split('|',3)
 assert re.search(must,text,re.I) and not re.search(avoid,text,re.I),key
samples=re.split(r'(?m)^## E\d · ',read(work/'增强边界.md'))[1:]
assert len(samples)==7
for i,s in enumerate(samples):
 pair=re.findall(r'(?m)^(?:初版|终稿|输出) (.+)',s)
 assert len(pair)==(1 if i in (4,5) else 2)
 for v in pair:
  assert re.search(['could.*fresh','may.*self-discharge','electrode-resolved','unverified','electrodes were dried','95%.*5000','SEM images'][i],v)
  assert not re.search('first ever|unprecedented|demonstrates|caused by|because|owing to',v,re.I)
 assert numbers(pair[0])==numbers(pair[-1])
print('T01–14 and E1–7 saved text checks passed')

# Negative controls use one targeted mutation at a time.
for i,from_,to in [
 (0,'strong reducing agents','reducing agents'),(1,'approached zero','was zero'),
 (2,'60 °C','80 °C'),(3,'8.41 g','8.40 g'),(4,'3:7','7:3'),
 (5,'stripping and precipitating','stripping'),(6,'At 70 °C','According to Le Chatelier, at 70 °C')]:
 original=cases[i].split('### 1.1.2 终稿\n\n')[1].strip()
 assert from_ in original,from_
 try:check(i,original.replace(from_,to))
 except AssertionError:continue
 raise AssertionError(('missed mutation',i,from_))
print('Detected all 7 negative controls')
