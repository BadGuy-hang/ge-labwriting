from runtime import *
import shutil, ast
from collections import Counter
from difflib import SequenceMatcher
base=here.parents[1]
old=base/'写作语料/强化训练/v1.1.2'
def read(f):return f.read_text('utf-8-sig')
src=old/'ge-lab-writing'
dst=here/'ge-lab-writing'
if not dst.exists():shutil.copytree(src,dst)
entry=read(src/'SKILL.md').replace('v1.1.2','v1.2.0 Phase 4').replace('## 冻结与交付','''## 可选本机检索

仅限已确认的本地开发任务，按[检索协议](references/rag.md)分阶段调用。初稿核查用本段原文，终稿润色只用已核准初稿。投稿信只走信件。校对、直译、期刊格式和返修信跳过。无工具或无匹配时沿用本文件原流程。

## 冻结与交付''')
(dst/'SKILL.md').write_text(entry,'utf8')
shutil.copyfile(here/'protocol.md',dst/'references/rag.md')
raw=read(old/'check.py')
rules=ast.literal_eval(raw.split('rules=',1)[1].split('def numbers')[0])
def checks(i,t):
    ok=[bool(re.search(r.lstrip('!'),t,re.I))!=r.startswith('!') for r in rules[i]]
    if i in (1,6):
        s=next((q for q in t.split('. ') if '93.3%' in q),'')
        ok.append(('80 °C' in s and 'within 20 h' in s) if i==1 else ('optimal' in s and '70 °C' not in s and '18 min' not in s and 'within 18 min' in t and '70 °C' in t))
    return sum(ok)
reg=[json.loads(x) for x in read(here.parent/'phase2/snapshots'/engine.state['release']/'private/regression.jsonl').splitlines()]
data={x['id']:x['payload'] for x in reg}
cases=re.split(r'(?m)^## \d\d · ',read(old/'七段对照.md'))[1:]
assert len(cases)==7
out=['# 七段受控复写与检索记录','初稿沿用旧版并核查，终稿由本轮助手参考检索结果改写。老师修改的是历史稿，未对这两版评分。']
stats=[];log=[]
for i,c in enumerate(cases):
    key=f'R1-P{i+1:02}'
    p=data[key];zh=p['zh']; assert zh in c
    draft,b=re.findall(r'### 1\.1\.2 (?:初版|终稿)\s+([^\n]+)',c)
    sec='abstract' if i<2 else 'methods' if i<6 else 'conclusion'
    a=hints(zh,'manuscript_draft',sec)
    z=hints(draft,'manuscript_polish',sec)
    log.append(dict(key=key,draft=a,style=z))
    # Saved editorial decisions for this fixed corpus only. Never loaded by the skill.
    t=b
    if i==0:
        t='Spent lithium-ion batteries contain toxic electrolytes such as LiPF₆ and heavy metals. Improper disposal may cause irreversible ecological damage. These batteries are also rich in strategic metals such as lithium, cobalt, and nickel. Recycling them can improve economic returns, alleviate resource shortages, and reduce reliance on imported ores. Conventional pyrometallurgy is energy-intensive and generates substantial carbon emissions, whereas hydrometallurgy requires strong inorganic acids and strong reducing agents and produces large volumes of secondary wastewater. Direct regeneration requires high-purity feedstocks, limiting its application to spent batteries of complex composition.'
    if i==1:
        t=b.replace('We introduced malonic acid (MA) as a second leaching agent into an earlier system in which ascorbic acid (VC) was the sole leaching agent.', 'Building on an earlier system in which ascorbic acid (VC) was the sole leaching agent, we introduced malonic acid (MA) as a second leaching agent.').replace('we designed P204 to act as an H⁺ pump, transferring H⁺','P204 was designed to act as an H⁺ pump to transfer H⁺').replace('Guided by Le Chatelier’s principle','On the basis of Le Chatelier’s principle').replace('compartments. Net H⁺ consumption approached zero.', 'compartments so that net H⁺ consumption approached zero.')
    if i==3:t=b.replace('MA was then added to the five beakers','MA was then added to the VC in the five beakers')
    if i==4:t=b.replace('Di(2-ethylhexyl) phosphoric acid (P204) and sulfonated kerosene were mixed','The extractant was prepared by mixing di(2-ethylhexyl) phosphoric acid (P204) and sulfonated kerosene')
    if i==5:t=b.replace('served as both','was used as both').replace('followed by the addition of two 100 mL portions of deionized water.', 'and deionized water was added in two 100 mL portions.')
    if i==6:t=b.replace('In this work, we coupled MA/VC leaching with an H⁺ pump to develop a green continuous recycling process.', 'To address these limitations, we developed a green continuous recycling process that couples MA/VC leaching with an H⁺ pump.')
    assert Counter(re.findall(r'[0-9]+(?:\.[0-9]+)?',draft))==Counter(re.findall(r'[0-9]+(?:\.[0-9]+)?',t))
    assert re.findall('<sup>.*?</sup>',draft)==re.findall('<sup>.*?</sup>',t)
    teacher=p.get('teacher') or ''
    def sim(v):
        words=lambda x:re.findall('[a-z]+',x.lower())
        return round(SequenceMatcher(None,words(v),words(teacher),autojunk=False).ratio(),3) if teacher else None
    route=['SKILL','references/workflow','references/'+sec,'references/style']
    cost=lambda root:sum(size(read(root/(n+'.md'))) for n in route)
    extra=a['tokens']+z['tokens']
    stats.append([key,checks(i,b),checks(i,t),len(rules[i])+int(i in (1,6)),sim(b),sim(t),cost(src),cost(dst)+size(read(here/'protocol.md'))+extra,extra])
    out.extend(['## '+key,'### 中文',zh,'### 共同初稿',draft,'### v1.1.2',b,'### v1.2.0 受控复写',t,'### ge老师实改',teacher or '未见实改，不计相似度。','### 核查与润色参考',a['context'],z['context']])
(here/'三方对照.md').write_text('\n\n'.join(out),'utf8')
(here/'trace.json').write_text(json.dumps(log,ensure_ascii=False,indent=2),'utf8')
(here/'统计.md').write_text('|段落|旧版通过|新版通过|检查数|旧版词序相似度|新版词序相似度|旧规则 tokens|新规则含检索 tokens|其中检索|\n|---|---|---|---|---|---|---|---|---|\n'+'\n'.join('|'+'|'.join(map(str,r))+'|' for r in stats),'utf8')
print(stats)
print([sum(r[i] for r in stats) for i in (1,2,3,6,7,8)])

