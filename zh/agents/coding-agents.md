---
layout: concept
areas: [agents]
title: 编程 agent
---

[SWE-bench][swebench-2024] 从 12 个 Python 项目里收集了 2294 个真实的 GitHub 问题，让模型去修，刚发布时最好的模型只修好了 1.96%。[Terminal-Bench][terminal-bench-2026] 考的是在命令行里干活，2.0 版有 89 个任务，发布时前沿模型的得分都不到 65%。

成绩不只看模型，也看外面那层代码（harness），它决定模型能看到什么、能用什么工具。[Codex CLI][codex-cli-2026] 是 OpenAI 的。[pi][pi-coding-agent-2025] 走极简路线，不带子 agent 和计划模式，需要什么自己加。[DeepSeek Harness][deepseek-harness-2026] 的每个部分都是插件。

Anthropic 的 [Prithvi Rajasekaran][anthropic-harness-design-2026] 写道，harness 的每个部分都假设了一件模型自己做不到的事，模型变强，假设就会过时。文中的 harness 由规划、生成、评估三个 agent 组成。让它做一个游戏制作工具，Opus 4.5 单干用了 20 分钟、9 美元，做出来的游戏玩不了；用整套 harness 花了 6 小时、200 美元，能玩。第一次简化时一口气砍太多，效果掉了，后来改成一次只去掉一个部分；换成 Opus 4.6 后，就不用再把工作拆成一个个 sprint 了。文章的结论是，模型变强，有用的 harness 不会变少，只是换了地方。

Claude Code 也在做减法：针对 Opus 5 和 Fable 5，Anthropic [删掉了 80% 以上的系统提示词][anthropic-context-rules-2026]，在自己的编程评测上没有测出下降。Claude Code 的作者 Boris Cherny [希望它的 harness 越来越简单][cherny-lesse-interview-2026]（[笔记](../cherny-lesse-interview/)）。

[George Hotz][geohot-ai-is-smarter-than-me-2026] 说，Gemini Neon 是第一个写 [GPU kernel](../../infrastructure/agents-writing-kernels/) 比他强的模型（[配图](../ai-is-smarter-than-me/) · [次日回应][geohot-get-in-losers-2026]）。

{% include refs.md %}
