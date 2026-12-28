---
layout: concept
areas: [agents]
title: 上下文和记忆
---

## 上下文

任务一长，内容就装不下。[Recursive Language Models][rlm-2026] 把长文本放在外面，让模型写代码去翻，再调用自己处理其中一段，输入最多可以比上下文窗口长一百倍。[Context Language Models][context-lm-2026] 把上下文当成一个文件，留什么、删什么由模型自己决定。

## 记忆

聊得太久，agent 怎么记住以前的事？常用的考题是 [LoCoMo][locomo-2024] 和 [LongMemEval][longmemeval-2025]：给一段很长的聊天记录，问里面的细节。

做法有两种。一种是先整理再存：[Mem0][mem0-2025] 从对话里抽出要点，[Zep][zep-2025] 存成带时间的知识图谱，[Hindsight][hindsight-2025] 把事实、经历和看法分开存。另一种是留着原文，用的时候再找：[HippoRAG][hipporag-2024] 靠图谱检索，[zg][zvec-grep-2026] 让 agent 自己按关键词或意思搜。

哪种好还有争论。[Fidelity Before Structure][fidelity-before-structure-2026] 只换存法，其他都不变，存原文在 LoCoMo 上高 15.9 分。[MemoryTax][memorytax-2026] 在一段 LoCoMo 对话上发现，Mem0 只有配 GPT-4o-mini 时才比直接读全文强；换成 Claude Opus 5.5，让 agent 自己搜原文最准，花的钱还不到读全文的一半。

Claude Code 也是直接搜原文。[作者 Boris Cherny 说][cherny-lesse-interview-2026]，它以前用向量数据库找代码，后来不用了；现在的记忆就是纯文本文件，由模型自己写、自己搜（[笔记](../cherny-lesse-interview/)）。这是在代码上的经验，没有给数字。[Anthropic 的指南][anthropic-context-engineering-2025]说，用的时候再搜，不会碰上过期的索引，但事先取一部分更快；法律、金融这类变化少的材料，可能更适合两种混着用。

把学到的东西直接写进权重，是[持续学习](../../post-train/continual-learning/)。

{% include refs.md %}
