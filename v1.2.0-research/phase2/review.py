"""Render a local review copy of the verified snapshot, outside the index."""
from verify import here, read, snapshot, verify, load, table
from collections import Counter
import json

release = read(here/'CURRENT').strip()
root = snapshot(release)
verify(root)
p = root/'private'
cards = load(root/'local/knowledge.jsonl')
segments = load(p/'segments.jsonl')
papers = load(p/'papers.jsonl')
phrases = table(p/'phrases.csv')
stages = {'draft_check':'初稿核查','style':'个性化润色','letter':'投稿信'}
sections = dict(general='通用',title='标题',abstract='摘要',introduction='引言',methods='方法',
                results='结果',discussion='讨论',conclusion='结论',caption='图注',letter='投稿信')
prefix = 'snapshots/'+release+'/'
lines = ['# 写作知识审阅目录', '', f'快照 `{release}` · [说明](README.md) · [逐条索引]({prefix}private/sources.csv) · [修订核对]({prefix}private/revisions.csv)', '',
         '仅供本地核对。下列规则和占位示例由 AI 归纳，未经过 ge老师逐条确认。请勿整体作为提示词。来源编号可在逐条索引中回查。', '']
def row(*items):
    lines.append('| '+' | '.join(str(x).replace('|','&#124;').replace('\n',' ') for x in items)+' |')
for stage,heading in stages.items():
    selected = [x for x in cards if x['stage']==stage]
    lines.extend([f'## {heading}（{len(selected)} 条）',''])
    for key,sec in sections.items():
        items = [x for x in selected if x['section']==key]
        if not items:
            continue
        lines.extend(['### '+sec,''])
        row('类别和主题','使用方法','示例','限制','依据')
        row('---','---','---','---','---')
        for c in sorted(items,key=lambda x:x['topic']):
            refs = '、'.join(c['source_ids'])
            if c['origin']=='paper_phrase':
                refs = '、'.join(q.split(':')[-1] for q in c['source_groups'])
            row(c['kb']+' '+c['topic'],c['guide'],'`'+c['example']+'`',c['limit'],refs)
        lines.append('')
assert all(c['section'] in sections for c in cards)
lines.extend(['## 论文表达的依据','', '覆盖率的分母为该章至少有一段通过筛选的论文。加权覆盖率只用一次既有论文权重。每篇只计一次。',''])
row('章节','观察短语','命中篇数 / 可用篇数','加权覆盖率','收录')
row('---','---','---','---','---')
for x in phrases:
    row(sections[x['section']],x['trigger'],x['count']+' / '+x['eligible'],f"{float(x['coverage']):.2%}",'是' if x['used']=='True' else '否')
lines.extend(['','## 逐篇证据覆盖','', '正文统计含图注和综述。零段参与统计的材料仍保留证据与定位。风险标签可能同时出现。',''])
row('论文','年份','权重','正文段','SI 段','可计入短语统计的正文段','正文排查标签')
row('---','---','---','---','---','---','---')
for m in sorted(papers,key=lambda x:x['paper']):
    seg = [x for x in segments if x['paper']==m['paper']]
    main = [x for x in seg if not x['section'].startswith('si_')]
    flags = Counter(f for x in main for f in x['flags'])
    row(m['paper'],m['year'],m['weight'],len(main),len(seg)-len(main),sum(x['eligible_phrase'] for x in main),
        '、'.join(f'{k} × {v}' for k,v in flags.items()) or '—')
(here/'审阅目录.md').write_text('\n'.join(lines)+'\n',encoding='utf8')
print('Review',release,len(cards),len(papers))

