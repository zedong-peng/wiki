---
layout: topic
area: agents
title: Agent
---

Agent 是能自己用工具、一步步把事做完的模型。基本的做法来自 [ReAct][react-2022]：想一步，做一步，看到结果再想下一步。[Pluribus][pluribus-2019] 不是语言模型，它和自己的五个副本对打，学会了六人德州扑克，赢了顶尖的职业选手。

在实际落地里，进展最快的是软件工程：[编程 agent](coding-agents/) 给模型套上决定上下文与工具边界的 harness，而[形式化验证](../formal-verification/)既用来证明 harness 的关键部分没有 bug，也成了 agent 写证明的对象。更进一步，agent 已经开始做[自我改进](self-improvement/)——修改自己的 harness、加速 AI 研究本身——并在日常工作里成群协作，这部分见[和 agent 一起工作](working-with-agents/)。在模型权重之外怎么管长上下文和跨会话记忆，见[上下文和记忆](memory/)。

## 通用能力 {#general-ability}

看模型的综合能力，可以看 [Artificial Analysis 指数][artificial-analysis-evals-2026]，它把九项测试合成一个分数；还有 [HLE][hle-2025]，2500 道各学科专家出的难题。[AA-Omniscience][aa-omniscience-2025] 用 6000 道题测事实记忆和幻觉：答对加分、乱答扣分、放弃得 0 分。[FrontierPhysics][frontierphysics-2026] 用 42 位物理学家出的 56 个端到端科研任务测 agent，26 种配置最高只通过 168 次运行中的 46 次。

{% include refs.md %}
