"""Local host prefilter. Each request is independent."""
import sys,json,re
from pathlib import Path
from functools import lru_cache
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent/'phase3'))
from bridge import lookup,TASKS
from rag import Engine,size,SECTIONS,OTHER_TASK

@lru_cache(maxsize=1)
def engine():
    return Engine()

science=re.compile(r'回收|recycl|比容量|比电容|mAh|F/g|阈值|配比|体积比|摩尔比|效率|萃取|反萃|浸出|电极|正极|负极|机理|机制|归因|显著|证明|首次|衰减|峰位|电压|阻抗|扩散|对照|极性|浓度|应力|容量|强度|electrod|capacit|mechanis|attribut|statistic|efficien|diffus|ratio\b|threshold|leach|extractant|significant|prove\b|first time|kinetic|cathode|anode',re.I)
style=re.compile(r'whereas|although|despite|attributed|consistent with|compared (?:with|to)|however|herein|synerg|nevertheless|in contrast|respectively|thereby|whereby|which|limitation|in this work|优势|转折|衔接|并列|因果|图注|对比|过渡|润色难点',re.I)
def route(text,task,section,remaining=160,exclude=None,focus=False):
    def skip(reason):
        return dict(context='',tokens=0,ids=[],status=reason,called=False)
    if task not in TASKS or section not in SECTIONS or (task=='cover_letter')!=(section=='letter'):
        return skip('unsupported')
    if not isinstance(text,str) or not text.strip() or len(text)>16000 or OTHER_TASK.search(text):
        return skip('invalid')
    if type(remaining)!=int or remaining<60 or type(focus)!=bool:
        return skip('budget_or_input')
    stage=TASKS[task]
    hard=bool(science.search(text))
    complex_prose=bool(style.search(text)) or len(re.findall(r'\b[a-z]+\b',text,re.I))>=85
    quantities=len(re.findall(r'\d+(?:\.\d+)?\s*(?:mL|[μm]?g|°C|h\b|min\b|M\b|%|mol|mA)',text,re.I))
    multi=focus or (section=='methods' and quantities>=3) or (stage=='draft_check' and (quantities>=3 or re.search(r'配比|体积比|ratio\b|阈值',text,re.I)))
    complex_prose=complex_prose or (section=='methods' and quantities>=3)
    hard=hard or quantities>=3
    if not focus and not (stage=='letter' or (hard if stage=='draft_check' else complex_prose)):
        return skip('simple')
    try:
        r=lookup(engine(),dict(task=task,stage=stage,section=section,query=text,
                  top_k=2 if multi else 1,remaining=min(160 if multi else 110,remaining),exclude_families=exclude or []))
    except (ValueError,ImportError,RuntimeError,OSError):
        return skip('unavailable')
    return dict(r,called=True)
if __name__=='__main__':
    for line in sys.stdin:
        try:print(json.dumps(route(**json.loads(line)),ensure_ascii=False),flush=True)
        except (ValueError,TypeError,KeyError):print('{"status":"invalid","context":""}',flush=True)

