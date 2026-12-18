from audit import *
def minimal(a,b):
 if re.search(r'[^\x20-\x7e]|[<>^=\\@#$%{}]',a+b):return False
 if not all(t[0].isupper() and t.endswith('.') for t in (a,b)):return False
 if re.findall(r'[.?!:;()/+\-]',a)!=re.findall(r'[.?!:;()/+\-]',b):return False
 def lexical(t):return [w for w in re.findall(r"\w+|[^\w\s,]",t.lower()) if w not in {'a','an','the'}]
 if lexical(a)!=lexical(b):return False
 if a.lower().replace(' ','')==b.lower().replace(' ',''):return False
 return True
with open('minimal_review.jsonl','w',encoding='utf8') as out:
 c=Counter()
 for l in open('review_pool.jsonl',encoding='utf8'):
  x=json.loads(l)
  if minimal(x['source'],x['target']):
   put(out,x);c[x['split']]+=1
 print('minimal',c)
 print('manual minimal',sum(not score(*pair(x)) and minimal(*pair(x)) for x in m))

