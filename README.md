<!-- Header -->
<p align="center">
    <img src="https://capsule-render.vercel.app/api?type=waving&color=timeGradient&height=300&&section=header&text=Hi%20There&fontSize=90&fontAlign=50&fontAlignY=30&desc=I'm%20Yantao%20Yu&descAlign=50&descSize=30&descAlignY=60&animation=twinkling"/>
</p>

<!-- Welcome -->
<p align="center">
    <img src="https://readme-typing-svg.demolab.com?font=Orbitron&size=25&pause=1000&center=true&vCenter=true&random=false&width=600&lines=Welcome+to+my+GitHub+profile+page+!"/>
</p>

<!-- Contribution -->
<!-- 
<p align="center">
    <img align="center" width="400" src="https://github-readme-stats.vercel.app/api?username=oatnayuy&theme=transparent&show_icons=true&hide_border=true&show=reviews&hide_title=true&hide=contribs" />
    <img align="center" width="400" src="https://streak-stats.demolab.com?user=oatnayuy&theme=transparent&date_format=%5BY.%5Dn.j&hide_border=true" />
</p>
 -->
 
<!-- Contribution Graph -->
<p align="center">
    <img width="800"
         src="https://github-readme-activity-graph.ashutosh-dwivedi0710.workers.dev/graph?username=oatnayuy&theme=github-compact&hide_border=true&area=true&custom_title=Contribution%20Graph"/>
</p>

## 开源协作

- **[Hindsight · 增量刷新漏读](https://github.com/hindsightai/hindsight/issues/7477)**　我用两个 PostgreSQL 事务复现了漏读。先写入的记忆后提交，刷新进度已经越过它的时间戳，下一轮也读不到它。上游随后合并了[修复和回归测试](https://github.com/hindsightai/hindsight/pull/7566)。
- **[Freefall · 视觉 Agent 重试](https://github.com/walidboulanouar/freefall/pull/1606)**　模型刚要求放大屏幕局部，重试时却丢了放大图。我提交的 PR 让模型在重试同一帧时保留裁剪图和坐标，画面换帧后丢弃旧图。
- **[Honcho · 记忆排序](https://github.com/plastic-labs/honcho/issues/1599#issuecomment-7694522276)**　从 101 条记忆中取最近 100 条，恰好有 3 条记录时间戳相同，只能保留其中 2 条。我在两处查询中用 `id` 确定先后顺序，并在个人分支上补了[回归测试](https://github.com/oatnayuy/honcho/commit/428d1fdcb176b53084d51f8406a73a765ffc8548)。

## Agent 与推理服务

- **[LUCA](https://github.com/oatnayuy/LUCA)**　怎样判断 Agent 真的查过记忆？我在[回归测试](https://github.com/oatnayuy/LUCA/blob/a62aca726dc0c383e27c8179b75a967766d19924/src/tests/eval-integrity.test.ts#L13-L45)里核对本轮工具调用、实际读取和返回结果，区分「查过但没找到」和「只引用了上轮答案」。
- **[Agent Orchestration Lab](https://github.com/oatnayuy/agent-orchestration-lab)**　用同一批客服工单对比单 Agent 和多角色协作的成功率、耗时与 token 消耗。两组工单编号不一致时，[评测程序](https://github.com/oatnayuy/agent-orchestration-lab/blob/5d233db5ecb6a807072a948aaf598560fca3e58e/evals/runner.py#L116-L152)会拒绝生成报告。
- **[Ollama Gateway](https://github.com/oatnayuy/ollama-gateway)**　多个团队共用 GPU 时，[调度器](https://github.com/oatnayuy/ollama-gateway/blob/24cf3a77e27b5a54c6b98a8799e198a343cc9f29/internal/policy/affinity_test.go#L69-L133)让专属节点优先处理本团队的请求，队列空了才接手其他团队的同模型任务。

## 技术笔记

- [用户改了偏好，Agent 还会照旧回答吗？](https://yuyantao.com/blog/agent-context-memory/)
- [GraphRAG 如何从一个人名追到原文证据？](https://yuyantao.com/blog/graphrag/) · [示例代码](https://github.com/oatnayuy/GraphRAG)
- [为什么 Word 里看得见的标题编号，用 Python 读出来就消失了？](https://yuyantao.com/blog/docx-numbering-restore/) · [docx-reader](https://github.com/oatnayuy/docx-reader)
- [MySQL 查询一个 21 位 ID，为什么会命中另一个只差 1 的值？](https://yuyantao.com/blog/mysql-varchar/)
