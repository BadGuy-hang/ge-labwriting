from extract import *
import functools,difflib
from collections import Counter
terms="""超级电容器|supercapacitor
自放电|self.discharge
电容|capacitan
容量|capacity
活性炭|activated carbon
凝胶|gel
电解|electroly
电极|electrode
锌|zinc|zn
离子|ion
碳|carbon
石墨烯|graphene
多孔|porous
孔径|pore size
柔性|flexib
纤维素|cellulose
导电|conduct
电流密度|current densit
能量密度|energy densit
功率密度|power densit
循环|cycl
保持|retain|retention
稳定|stab
温度|temperature
电压|voltage
阻抗|impedance
水热|hydrothermal
水系|aqueous
锂|lithium
钴|cobalt
镍|nickel
锰|manganese
浸出|leach
提取|extract
回收|recover|recycl
低共熔|deep eutectic
选择性|selectiv
沉淀|precipitat
分离|separat
焙烧|roast
还原|reduc
氧化|oxid
正极|cathode|positive electrode
负极|anode|negative electrode
废|spent|waste
机理|mechanism
复合|composite
合成|synthes
表征|characteriz
结果|result
掺杂|dop
光|photo
比表面积|surface area
吸附|adsorp
展望|prospect|outlook
综述|review"""
def split(t,cn):
 t=re.sub(r'(?i)\b(e\.g|i\.e|fig|vs|et al|approx)\.',lambda m:m[0].replace('.','§'),t)
 if cn:t=re.sub(r'(?<!\d)\.(?=\s*[一-鿿])|(?<=\d)\.(?=\s+[一-鿿])', '.\n',t)
 return [a.strip().replace('§','.') for a in re.split(r'(?<=[。！？])\s*|\n' if cn else r'(?<=[.?!])\s+(?=[A-Z0-9(“])',t) if a.strip()]
@functools.lru_cache(None)
def features(t,cn):
 t=unicodedata.normalize('NFKC',t).replace('−','-').replace('–','-')
 tags={p.partition('|')[0] for p in terms.splitlines() if (p.partition('|')[0] in t if cn else re.search(p.partition('|')[2],t,re.I))}
 tags.update(re.findall(r'[A-Z][a-zA-Z0-9]*[A-Z0-9][a-zA-Z0-9]*',t))
 nums=re.findall(r'\d+(?:\.\d+)?',re.sub(r'(?<=\d),(?=\d{3}\b)','',t))
 units=re.findall(r'%|°\s*C|mAh|mF|Wh|mV|(?<![A-Za-z])[FAVW](?![a-zA-Z])',t)
 return tags,nums,units
def compare(a,b):
 x,n,u=features(a,True);y,m,v=features(b,False)
 inter=sorted(x&y)
 ratio=len(b)/max(1,len(a))
 j=len(inter)/max(1,len(x|y))
 num=2*sum((Counter(n)&Counter(m)).values())/max(1,len(n)+len(m))
 score=1.1+2*j+.25*min(3,len(inter))-1.5*abs(math.log(ratio/3.6))
 if n or m:score+=3*num-1.6
 risks=[]
 if n!=m:risks.append('numbers')
 if u!=v:risks.append('units')
 if not 1.75<=ratio<=5.9:risks.append('length')
 if len(inter)<2 and not (n==m and len(n)>=2):risks.append('weak')
 if len(a)<15 or len(b.split())<7:risks.append('short')
 if bool(re.search('未|无需|无须|不需要|不能|不含',a))!=bool(re.search(r'\b(no|not|without|cannot|free)\b',b,re.I)):risks.append('negation')
 return score,risks,inter
def align(d):
 z=split(d['zh'],True);e=split(d['en'],False)
 dp={(0,0):(0,[])}
 for i in range(len(z)+1):
  for j in range(len(e)+1):
   if (i,j)==(0,0):continue
   choices=[]
   for h,k in [(1,1),(1,2),(2,1),(1,3),(1,0),(0,1)]:
    if (i-h,j-k) not in dp:continue
    val,path=dp[i-h,j-k]
    a=''.join(z[i-h:i]);b=' '.join(e[j-k:j])
    if h*k:
     score,flags,anchors=compare(a,b);score-=.55*(h+k-2)
     if h+k>2:flags.append('merge')
    else:score,flags,anchors=-1.0,['gap'],[]
    choices.append((val+score,path+[dict(zh=a,en=b,z_idx=list(range(i-h+1,i+1)),e_idx=list(range(j-k+1,j+1)),relation=f'{h}:{k}',flags=flags,anchors=anchors,score=round(score,3))]))
   dp[i,j]=max(choices,key=lambda q:q[0])
 return dp[len(z),len(e)][1]
docs=[json.loads(l) for l in open('papers.jsonl',encoding='utf8')]
docs=[d for d in docs if not re.search('机械力环境化学',d['zh_title'])]
for d in docs:
 d['priority']=round((1 if d['genre']=='research_candidate' else .6)*(.93**(2026-d['year']))*(1+.12*math.log1p(d['jif2025'] or 0)),4)
 d['group']=hashlib.sha256(d['doi'].encode()).hexdigest()[:12]
docs.sort(key=lambda d:-d['priority'])
out=[]
for topic in sorted({d['topic'] for d in docs}):
 bucket=sorted([d for d in docs if d['topic']==topic],key=lambda d:d['group'])
 for pos,d in enumerate(bucket):d['split']=['reserve','dev','train','train','train','train','train','train','train','train'][pos%10]
for d in docs:
 for idx,r in enumerate(align(d)):
  r.update({k:d[k] for k in ['doi','group','split','topic','priority','approved','license','url','genre','year']})
  r['id']=d['group']+f'-{idx+1:02}'
  r['status']='gap' if 'gap' in r['flags'] else ('review' if r['flags'] or r['score']<2.0 else 'shortlist')
  r['task']='zh_en_abstract';out.append(r)
dump('corpus',docs);dump('alignment',out)
print(Counter(d['topic'] for d in docs),Counter(d['split'] for d in docs),Counter(r['status'] for r in out),Counter(r['relation'] for r in out))

