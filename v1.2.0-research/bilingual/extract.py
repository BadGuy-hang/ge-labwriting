from fetch import *
import csv,html,unicodedata,collections,math
from datetime import date
def clean(t):
 t=html.unescape(t).replace('\u200b','').replace('\xad','').replace('\xa0',' ')
 return re.sub(r'\s+',' ',t).strip()
def text(tag):
 for a in tag.select('sup,sub'):
  if a.name=='sup':a.insert_before('^')
 return clean(tag.get_text())
def parse(f):
 u=f.read_text()
 if '/CN/' not in u or 'volumn' in u or 'Volumn' in u:return
 h=f.with_suffix('').with_suffix('.html')
 s=BS(h.read_text(encoding='utf8',errors='replace'),'html.parser')
 def fields(k):return [clean(BS(a.get('content',''),'html.parser').get_text()) for a in s.select('meta[name=citation_'+k+']')]
 def first(k):return next(iter(fields(k)),'')
 doi=first('doi').lower().strip()
 titles=fields('title')
 z=e=''
 for a in s.select('strong,b'):
  key=a.get_text(strip=True).lower().strip(' :：')
  if key not in ('摘要','abstract'):continue
  t=clean(re.sub(r'^(摘要|abstract)\s*[:：]?\s*','',text(a.parent),flags=re.I))
  if key=='摘要' and not z:z=t
  if key=='abstract' and not e:e=t
 if 'sioc-journal' in u:
  for p in s.select('#collapseOne p'):
   if len(p.text)<90:continue
   if re.search('[一-鿿]',p.text) and not z:z=text(p)
   elif not re.search('[一-鿿]',p.text) and not e:e=text(p)
  z=re.sub('^摘要[：:]? *','',z);e=re.sub('^Abstract[：:]? *','',e)
 y=first('publication_date')[:4]
 if not (doi.startswith('10.') and y.isdigit() and len(titles)>1 and len(z)>75 and len(e)>180):return
 if len(re.findall('[一-鿿]',e))>2 or '�' in z+e:return
 title=titles[0];w=title+z
 if re.search('晶硅|塑料摩擦|废旧电路板|锂云母|废铅膏',title):return
 if re.search('超级电容|超电容|微型电容|离子电容|双电层电容|比电容',w):topic='电容器'
 elif re.search('废旧|失效锂|退役|正极废料|提锂|回收.*锂|锂.*回收|锂.*浸出|浸出.*锂',w):topic='回收'
 elif re.search('锌离子电池|锌锰电池|锌负极|水系锌|凝胶电解质|凝胶复合电解质',w):topic='锌电与凝胶'
 elif re.search('镍钴锰|三元正极|Ni.*Co.*Mn|层状双金属',title):topic='正极材料'
 else:return
 jif={'10.15541':1.7,'10.3866':13.5,'10.6023':2.3}.get(doi.split('/')[0])
 return dict(doi=doi,year=int(y),journal=first('journal_title'),jif2025=jif,url=u,sha256=hashlib.sha256(h.read_bytes()).hexdigest(),cache=str(h),topic=topic,genre='review' if re.search('综述|进展|展望|review|perspective',title+titles[1],re.I) else 'research_candidate',zh_title=title,en_title=titles[1],zh=z,en=e,translation_origin='journal_parallel_unverified',license='unverified',approved=False)
def dump(file,data):
 with open(file+'.jsonl','w',encoding='utf8') as o:
  for v in data:print(json.dumps(v,ensure_ascii=False),file=o)
if __name__=='__main__':
 docs={};dups=0
 for f in sorted(Path('cache').glob('*.url.txt')):
  d=parse(f)
  if d:
   if d['doi'] in docs:dups+=1
   docs[d['doi']]=d
 print(len(docs),dups,collections.Counter(d['journal'] for d in docs.values()))
 dump('papers',docs.values())
