from fetch import *
from urllib.parse import urljoin
base='https://www.jim.org.cn/CN/article/showOldVolumn.do'
s=fetch(base)
urls=list(dict.fromkeys(urljoin(base,a['href']) for a in s.select('a[href*=volumn_]')))[:60]
batch(urls)
items={}
for f in Path('cache').glob('*.url.txt'):
 u=f.read_text()
 if 'volumn_' not in u:continue
 for a in fetch(u).select('a[href]'):
  t=a.get_text(strip=True)
  if re.search('超级电容器|离子电容器|自放电|微型电容|电池回收|退役|废旧|水凝胶电解质|锌离子电池|层状双|双金属氢氧化物|印刷.*电极|锌.*凝胶|锌.*电解液',t) and re.search('10.15541|abstract/abstract',a['href']):items[urljoin(u,a['href'])]=t
Path('hits.json').write_text(json.dumps(items,ensure_ascii=False,indent=2),encoding='utf8')
print(len(items));batch(list(items)[:65])
