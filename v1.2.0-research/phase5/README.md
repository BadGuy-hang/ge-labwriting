# Phase 5 · 自适应检索与整篇盲评

当前为本地开发版。[结果明细](results.json) · [本地技能](ge-lab-writing/SKILL.md) · [路由](adaptive.py) · [盲评](blind.py)

## 已验证的变化

使用 Phase 4 相同的中文和冻结初稿，固定 14 次任务、预设主题和 o200k_base 口径。规则费用按每段独立加载，含返回给模型的 context，不含工具 JSON、正文、历史缓存或输出。没有重新生成英文。

|版本|调用次数|目标命中|参考 tokens|
|---|---:|---:|---:|
|Phase 4|14|13|1678|
|[单条优先](first.json)|10|7|769|
|[放宽核查](second.json)|14|11|1357|
|Phase 5|14|13|1536|

七段规则加检索合计从 16423 降至 14356，约省 12.6%。其中 142 来自返回文本，1925 来自将协议移至宿主及缩短入口。相对 v1.1.2 的 12603 仍高约 13.9%。R1-P04 润色仍未命中。多数量、配比和复杂方法段保留较高预算，这批材料没有减少调用数。额外四条简单方法句均跳过。基准参与调试，不能衡量新稿质量。

## 跨平台

本机 Full 宿主使用本目录技能及同级 Phase 3，python -B -X utf8 adaptive.py 每行接收一个 UTF-8 JSON 请求，例如

```json
{"text":"比容量和比电容单位如何区分","task":"manuscript_draft","section":"general","remaining":140,"exclude":[],"focus":false}
```

宿主确认任务，初版传中文或原始英文，manuscript_polish 只传冻结初稿，cover_letter 只配 letter。每次只传 context 给离线模型。focus 为明确疑难项手动开启，不能越过任务与来源限制。exclude 传文章族 ID。简单句、低预算、非支持任务跳过。无工具平台继续使用已复核包结构的 [Lite](../phase4/Lite.zip) 或 [Knowledge](../phase4/Knowledge.zip)，不提供动态检索。未在外部平台实测。运行 bench.py 可重建本地技能与结果。

## 文章级独立盲评

尚无合格原稿。唯一收件与首轮原件哈希相同，禁止计入。python -B -X utf8 blind.py 仅初筛散列。另须核对同 DOI、作者稿、SI、近似改写与历史批改来源。整篇留出，冻结技能和索引，测试结束前禁止训练。老师答案单独封存。

1. 同一原稿按段编号，预先登记每段独立事实、限定条件、指标、术语和跨节一致性要求。使用相同模型、采样设置与用户指令，两个干净会话各只加载一版规则，独立产出初稿和终稿，不看对方和老师答案。逐次记录同口径输入 tokens。若要比较实际账单，另存平台用量记录。
2. 在 private 中保存输入 JSON，original 为相对原件路径，source 是各段字符串数组。v112 和 v120 分别包含 draft、final 同长度数组和 tokens 整数。确认独立生成和稿件族排查后设置 independent_runs 和 family_reviewed 为 true。工具只做部分重复检测，标志需据实填报。
3. python -B -X utf8 blind.py pack private/input.json 按整篇随机分配 A/B。只给评阅人 review.json，不提供 key.json、元数据、工具调用或耗时。将填写结果另存到同目录 filled.json，保留原表。锁定评分后执行 python -B -X utf8 blind.py score 路径/filled.json 得到 scored.json。
4. claims 为统一原文主张数，retained 为完整保留数。unsupported 计无依据新增，contradictions 计反向、错因果、范围改变。numbers_checked 与 numbers_wrong 按数值、单位、条件绑定统计，terms_checked 与 terms_wrong 按术语使用机会统计。无分母时不评分。工具另提示初稿到终稿数字集合改变的段号，不自动判错。notes 必填段号和理由。先判科学性，关键事实错误不得靠风格加分抵消。
5. style 看表达精确、句子主语、节奏和证据强度，coherence 看跨章逻辑、缩写一致和结论与结果对应。均按 1–5 分，1 需重写，3 需局部调整，5 可直接采用。建议两人独立评分后再处理分歧。按文章逐篇报告，不将段落当独立论文。解盲后再与老师实改核对。
6. smoke.py 仅验证合成数据打包及计分链路，不能作为实验结论。
