import requests,sys,re,time,hashlib,concurrent.futures as cf,json
from pathlib import Path
sys.path.insert(0,'../../.libs')
from bs4 import BeautifulSoup as BS
def fetch(url):
 f=Path('cache')/(hashlib.sha256(url.encode()).hexdigest()[:20]+'.html')
 f.parent.mkdir(exist_ok=True)
 if not f.exists():
  try:
   time.sleep(.45);r=requests.get(url,timeout=14);r.raise_for_status()
   if len(r.content)<3000:raise ValueError('short')
   f.write_bytes(r.content);f.with_suffix('.url.txt').write_text(url,encoding='utf8')
  except Exception as e:print(url,str(e)[:24]);return
 return BS(f.read_bytes().decode('utf8','replace'),'html.parser')
def batch(urls):
 with cf.ThreadPoolExecutor(3) as p:list(p.map(fetch,dict.fromkeys(urls)))
if __name__=='__main__':batch(sys.argv[1:])
