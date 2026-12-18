from pathlib import Path
import sys,json,re
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent/'phase3'))
from bridge import lookup
from rag import Engine,size
engine=Engine()
def hints(text,task,section,remaining=160,exclude=None):
    if task not in ('manuscript_draft','manuscript_polish','cover_letter'):return {}
    stage={'manuscript_draft':'draft_check','manuscript_polish':'style','cover_letter':'letter'}[task]
    return lookup(engine,dict(task=task,stage=stage,section=section,query=text,remaining=remaining,top_k=2,exclude_families=exclude or []))
if __name__=='__main__':
    for line in sys.stdin:
        try:print(json.dumps(hints(**json.loads(line)),ensure_ascii=False),flush=True)
        except (ValueError,TypeError,KeyError):print('{}',flush=True)

