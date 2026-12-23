---
layout: topic
area: agents
title: Agent
---

Agent 是能自己用工具、一步步把事做完的模型。基本的做法来自 [ReAct][react-2022]：想一步，做一步，看到结果再想下一步。

## 编程 agent

[SWE-bench][swebench-2024] 从 12 个 Python 项目里收集了 2294 个真实的 GitHub 问题，让模型去修，刚发布时最好的模型只修好了 1.96%。[Terminal-Bench][terminal-bench-2026] 考的是在命令行里干活，2.0 版有 89 个任务，发布时前沿模型的得分都不到 65%。

成绩不只看模型，也看外面那层代码（harness），它决定模型能看到什么、能用什么工具。[Codex CLI][codex-cli-2026] 是 OpenAI 的。[pi][pi-coding-agent-2025] 走极简路线，不带子 agent 和计划模式，需要什么自己加。

## 自我改进

这层代码也可以让 AI 来改。[Meta-Harness][meta-harness] 让 agent 读以前每个版本的代码、分数和运行记录，再写新版本，在 TerminalBench-2 上超过了最好的人工设计。[Darwin Gödel Machine][darwin-godel-machine-2025] 改自己的代码，把各种版本都留着继续改，SWE-bench 从 20% 升到 50%。[Live-SWE-agent][live-swe-agent-2025] 不用事先训练，一边修 bug 一边给自己写工具（[笔记](live-swe-agent/)）。

[GEPA][gepa-2025] 只改提示词：让模型读自己的运行记录，总结教训。六个任务上平均比强化学习高 6%，尝试次数最少只要三十五分之一。

## 上下文

任务一长，内容就装不下。[Recursive Language Models][rlm-2026] 把长文本放在外面，让模型写代码去翻，再调用自己处理其中一段，输入最多可以比上下文窗口长一百倍。[Context Language Models][context-lm-2026] 把上下文当成一个文件，留什么、删什么由模型自己决定。

## 记忆

聊得太久，agent 怎么记住以前的事？常用的考题是 [LoCoMo][locomo-2024] 和 [LongMemEval][longmemeval-2025]：给一段很长的聊天记录，问里面的细节。

做法有两种。一种是先整理再存：[Mem0][mem0-2025] 从对话里抽出要点，[Zep][zep-2025] 存成带时间的知识图谱，[Hindsight][hindsight-2025] 把事实、经历和看法分开存。另一种是留着原文，用的时候再找：[HippoRAG][hipporag-2024] 靠图谱检索，[zg][zvec-grep-2026] 让 agent 自己按关键词或意思搜。

哪种好还有争论。[Fidelity Before Structure][fidelity-before-structure-2026] 只换存法，其他都不变，存原文在 LoCoMo 上高 15.9 分。[MemoryTax][memorytax-2026] 在一段 LoCoMo 对话上发现，Mem0 只有配 GPT-4o-mini 时才比直接读全文强；换成 Claude Opus 5.5，让 agent 自己搜原文最准，花的钱还不到读全文的一半。

## 其他

看模型的综合能力，可以看 [Artificial Analysis 指数][artificial-analysis-evals-2026]，它把九项测试合成一个分数；还有 [HLE][hle-2025]，2500 道各学科专家出的难题。

[Pluribus][pluribus-2019] 不是语言模型。它和自己的五个副本对打，学会了六人德州扑克，赢了顶尖的职业选手。

{% include refs.md %}
