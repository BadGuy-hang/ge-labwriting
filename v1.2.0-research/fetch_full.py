from concurrent.futures import ThreadPoolExecutor
import urllib.request as u,hashlib,pathlib
P=pathlib.Path
n=151597694
f='pararev_full_without_annotation.jsonl'
def check():return P(f).exists() and hashlib.sha256(P(f).read_bytes()).hexdigest()=='bd5a078c2b544c9a53c0c2b3f22fe8d2c089d156682def9abd094b0f6b13f1ac'
if check():quit()
step=4194304
def fetch(i):
 p=P(f+'.'+str(i))
 e=min(i+step,n)-1
 for j in range(5):
  if check() or p.exists() and p.stat().st_size==e-i+1:return
  try:
   req=u.Request('https://huggingface.co/datasets/taln-ls2n/pararev/resolve/main/'+f,headers={'Range':f'bytes={i}-{e}'})
   with u.urlopen(req,timeout=35) as r:
    assert r.headers.get('Content-Range')==f'bytes {i}-{e}/{n}'
    data=r.read()
    assert len(data)==e-i+1
    p.write_bytes(data);print(i);return
  except Exception as ex:print(type(ex).__name__,i)
with ThreadPoolExecutor(6) as pool:list(pool.map(fetch,range(0,n,step)))
if not check():
 data=b''.join(P(f+'.'+str(i)).read_bytes() for i in range(0,n,step))
 assert hashlib.sha256(data).hexdigest()=='bd5a078c2b544c9a53c0c2b3f22fe8d2c089d156682def9abd094b0f6b13f1ac'
 P(f).write_bytes(data)
print('verified',check())
