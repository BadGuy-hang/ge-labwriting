from fetch import *
from urllib.parse import urljoin
base='https://jproeng.ipe.ac.cn/CN/article/showOldVolumn.do'
s=fetch(base)
urls=list(dict.fromkeys(urljoin(base,a['href']) for a in s.select('a[href*=volumn_]')))[:60]
batch(urls)
items={}
for f in Path('cache').glob('*.url.txt'):
 u=f.read_text()
 if 'jproeng' not in u or 'volumn_' not in u:continue
 for a in fetch(u).select('a[href]'):
  t=a.get_text(strip=True)
  if re.search('超级电容器|离子电容器|自放电|微型电容|电池回收|退役|废旧|回收.*锂|锂.*回收|提锂|浸出.*钴|锂.*浸出|正极.*再生|镍钴|活性炭.*电|多孔炭|深共熔|低共熔|水凝胶电解质|锌离子电池|层状双|双金属氢氧化物|印刷.*电极|锌.*凝胶|锌.*电解液',t) and re.search('10.12034|abstract/abstract',a['href']):items[urljoin(u,a['href'])]=t
Path('jpro.json').write_text(json.dumps(items,ensure_ascii=False,indent=2),encoding='utf8')
print(len(items));batch(list(items)[:65])
