---
layout: topic
area: agents
title: Agent
---

Agent 是能自己用工具、一步步把事做完的模型。基本的做法来自 [ReAct][react-2022]：想一步，做一步，看到结果再想下一步。

## 编程 agent

[SWE-bench][swebench-2024] 从 12 个 Python 项目里收集了 2294 个真实的 GitHub 问题，让模型去修，刚发布时最好的模型只修好了 1.96%。[Terminal-Bench][terminal-bench-2026] 考的是在命令行里干活，2.0 版有 89 个任务，发布时前沿模型的得分都不到 65%。

成绩不只看模型，也看外面那层代码（harness），它决定模型能看到什么、能用什么工具。[Codex CLI][codex-cli-2026] 是 OpenAI 的。[pi][pi-coding-agent-2025] 走极简路线，不带子 agent 和计划模式，需要什么自己加。[DeepSeek Harness][deepseek-harness-2026] 的每个部分都是插件。

[George Hotz][geohot-ai-is-smarter-than-me-2026] 说，Gemini Neon 是第一个写 GPU kernel 比他强的模型（[配图](ai-is-smarter-than-me/) · [次日回应][geohot-get-in-losers-2026]）。

## 自我改进

这层代码也可以让 AI 来改：在 TerminalBench-2 上，AI 写的版本超过了最好的人工设计。放到整个实验室的尺度上，METR 判断 Anthropic 现在在明确定义的任务上改进模型的速度，大约是 2024 年 3 月到 2025 年 10 月的两倍。见[自我改进](self-improvement/)。

## 形式化验证

模型会做什么没法证明，但 harness 的一部分可以证明，而且 agent 已经很会写证明了。见[形式化验证](../formal-verification/)。

## 和 agent 一起工作

2026 年 10 月，Anthropic 内部用得最多的平台上同时运行着约 43,000 个 agent，72% 的 agent 在十个以上的团队里工作。见[和 agent 一起工作](working-with-agents/)。

## 上下文和记忆

任务一长，内容就装不下，agent 还得记住很久以前说过的事。有的先整理再存，有的留着原文，用的时候再找，哪种好还有争论。见[上下文和记忆](memory/)。

## 其他

看模型的综合能力，可以看 [Artificial Analysis 指数][artificial-analysis-evals-2026]，它把九项测试合成一个分数；还有 [HLE][hle-2025]，2500 道各学科专家出的难题。[AA-Omniscience][aa-omniscience-2025] 用 6000 道题测事实记忆和幻觉：答对加分、乱答扣分、放弃得 0 分。[FrontierPhysics][frontierphysics-2026] 用 42 位物理学家出的 56 个端到端科研任务测 agent，26 种配置最高只通过 168 次运行中的 46 次。

[Pluribus][pluribus-2019] 不是语言模型。它和自己的五个副本对打，学会了六人德州扑克，赢了顶尖的职业选手。

{% include refs.md %}
