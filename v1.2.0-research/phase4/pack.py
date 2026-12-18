from pathlib import Path
import zipfile,re
here=Path(__file__).resolve().parent
dst=here/'ge-lab-writing'
docs={f.relative_to(dst).as_posix():f.read_text('utf-8-sig') for f in dst.rglob('*.md')}
for name,text in docs.items():
    for href in re.findall(r'\]\(([^)]+)\)',text):
        if '://' not in href:assert (dst/name).parent.joinpath(href).is_file()
docs.pop('references/rag.md')
docs['SKILL.md']=re.sub('## 可选本机检索.*?## 冻结与交付','## 冻结与交付',docs['SKILL.md'],flags=re.S).replace('Phase 4','Lite 预览版')
with zipfile.ZipFile(here/'Lite.zip','w',zipfile.ZIP_DEFLATED) as z:
    for name,v in docs.items():z.writestr('ge-lab-writing/'+name,v)
with zipfile.ZipFile(here/'Knowledge.zip','w',zipfile.ZIP_DEFLATED) as z:
    for name,v in docs.items():
        if name.endswith(('weighted.md','english-patterns.md','ge-style.md')):continue
        v=re.sub(r'\[([^\]]+)\]\([^)]+\)',r'\1',v)
        if name.endswith('style.md'):v=v.split('- 只在同义')[0]
        z.writestr(Path(name).name,v)
    z.writestr('入口.txt','按 SKILL.md 识别任务，每次只选 workflow 和对应章节，冻结后再用 style。投稿信只用 cover-letter。忽略未附的案例、权重、外部链接。不能隔离模块时优先手工按需附文件。禁止用示例补事实。')
for name in ('Lite','Knowledge'):
    with zipfile.ZipFile(here/(name+'.zip')) as z:
        assert not z.testzip()
        print(name,z.namelist())
from runtime import hints
assert not hints('test','unknown','general')
assert hints('投稿信贡献','cover_letter','letter')['context']
assert not hints('术语','manuscript_draft','general',0)['context']
print('OK')

