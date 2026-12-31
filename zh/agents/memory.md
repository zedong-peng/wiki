---
layout: concept
areas: [agents]
title: 上下文和记忆
---

## 上下文

任务一长，内容就装不下。[Recursive Language Models][rlm-2026] 把长文本放在外面，让模型写代码去翻。[Context Language Models][context-lm-2026] 让模型自己决定留什么、删什么。NVIDIA 的 [You don't need long context][no-long-context-2026] 指出，前沿开源模型生成尾部 token 的成本最高贵 7 倍，靠频繁压缩（compaction）在短上下文内跑长程任务几乎不掉点——即便在软件工程任务上每次上下文只执行一步动作也不会崩溃。

## 记忆

要记住很久以前说过的话，有两种做法，常用 [LoCoMo][locomo-2024] 和 [LongMemEval][longmemeval-2025] 来考：

- **先整理再存。** [Mem0][mem0-2025] 存要点，[Zep][zep-2025] 存成带时间的知识图谱，[Hindsight][hindsight-2025] 把事实、经历和看法分开存。
- **留着原文，用时再找。** [HippoRAG][hipporag-2024] 靠图谱检索（[HippoRAG 2][hipporag2-2025] 进一步结合原文段落，在事实、理解和联想记忆上都超过标准 RAG）；[zg][zvec-grep-2026] 让 agent 按关键词或意思搜。

最近的证据偏向留着原文，至少模型够强时是这样。只换存法时，存原文在 LoCoMo 上[高 15.9 分][fidelity-before-structure-2026]。在一个用 Claude Opus 5.5 的[小测试][memorytax-2026]里，搜原文最准，花的钱还不到读全文的一半。Claude Code [也是这么做的][cherny-lesse-interview-2026]，用文本文件，不用向量数据库（[笔记](../cherny-lesse-interview/)）。法律这类变化少的材料，[Anthropic 认为][anthropic-context-engineering-2025]可能更适合一边搜、一边事先取好一部分。

[Anthropic][anthropic-agent-memory-2026] 把 agent 记忆看作跨会话留下的笔记，认为记下一条记忆本质上是在预测未来会话会需要什么，并靠离线的“做梦（dreaming）”重放日志、纠错和逐层提炼。[RAG in a Trenchcoat][rag-in-a-trenchcoat-2026] 发现极简 RAG（BRIDGE，比全文省 17 到 154 倍 token）在回忆基准上就能追平 SOTA，但检索到不等于遵守：不改存储和检索，只把长期规则提到上下文顶部，规则遵循率就从 52.6% 升到 94.7%。

把学到的东西直接写进权重，是[持续学习](../../post-train/continual-learning/)。

{% include refs.md %}
