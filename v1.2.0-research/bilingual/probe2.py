import requests
import urllib.request as u,concurrent.futures as cf,pathlib
def get(kv):
 k,url=kv
 try:
  r=requests.get(url,timeout=15);r.raise_for_status();b=r.content;pathlib.Path(k+'.html').write_bytes(b);print(k,len(b),r.url,b[:45])
 except Exception as e:print(k,e)
with cf.ThreadPoolExecutor(5) as p:list(p.map(get,dict(es2='https://esst.cip.com.cn/CN/volumn/volumn_60.shtml',jim='https://www.jim.org.cn/CN/1000-324X/home.shtml',es='https://esst.cip.com.cn/CN/10.19799/j.cnki.2095-4239.2024.0007',ec='https://electrochem.xmu.edu.cn/CN/abstract/article/1006-3471/10404',ecv='https://electrochem.xmu.edu.cn/CN/archive/archive.shtml',esv='https://esst.cip.com.cn/CN/archive/archive.shtml',mat='https://www.jim.org.cn/CN/archive/archive.shtml').items()))
