from adaptive import *
import shutil,zipfile
old=here.parent/'phase4'
new=here/'ge-lab-writing'
read=lambda f:f.read_text('utf-8-sig')
if not new.exists():shutil.copytree(old/'ge-lab-writing',new)
entry=read(old/'ge-lab-writing/SKILL.md').replace('Phase 4','Phase 5')
entry=re.sub('## 可选本机检索.*?## 冻结与交付','本机宿主若提供分阶段参考，仅本阶段等义采用，冲突即弃。无参考沿用原流程。\n\n## 冻结与交付',entry,flags=re.S)
(new/'SKILL.md').write_text(entry,'utf8')
(new/'references/rag.md').write_text('本机宿主按需调用上一级 adaptive.py。正文不主动加载知识库。','utf8')
for name in ['Lite.zip','Knowledge.zip']:
    with zipfile.ZipFile(old/name) as z:assert not z.testzip()
cases=re.split(r'(?m)^## R1-P\d+',read(old/'三方对照.md'))[1:]
logs=json.loads(read(old/'trace.json'))
gold=read(here.parent/'phase3/r1.psv').splitlines()
assert len(cases)==len(logs)==len(gold)==7
rows=[]
for i,c in enumerate(cases):
    sec='abstract' if i<2 else 'methods' if i<6 else 'conclusion'
    key,*targets=gold[i].split('|')
    for j,(label,task) in enumerate([('中文','manuscript_draft'),('共同初稿','manuscript_polish')]):
        q=re.search('### '+label+r'\s+([^\n]+)',c)[1]
        a=logs[i]['draft' if not j else 'style']
        b=route(q,task,sec)
        def match(r):return any(engine().cards[x]['topic'] in targets[j].split() for x in r['ids'])
        rows.append(dict(key=key,task=task,old=a['tokens'],new=b['tokens'],called=b['called'],old_hit=match(a),new_hit=match(b),status=b['status'],ids=b['ids']))
assert not route('The powder was dried.','manuscript_polish','methods')['called']
assert not route('比容量','manuscript_draft','general',50)['called']
assert not route('比容量','proofread','general')['called']
assert route('投稿信贡献','cover_letter','letter')['context']
assert all(r['new']<=160 for r in rows)
anchor=here.parents[1]/'写作语料/强化训练/v1.1.2/ge-lab-writing/SKILL.md'
summary={k:sum(x[k] for x in rows) for k in ('old','new','called','old_hit','new_hit')}
summary['total']=12603+7*(size(entry)-size(read(anchor)))+summary['new']
print(summary,[r['key']+r['task'] for r in rows if r['old_hit'] and not r['new_hit']])
(here/'results.json').write_text(json.dumps(dict(summary=summary,rows=rows),indent=2),'utf8')

