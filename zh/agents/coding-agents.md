---
layout: concept
areas: [agents]
title: 编程 agent
---

[SWE-bench][swebench-2024] 从 12 个 Python 项目里收集了 2294 个真实的 GitHub 问题，让模型去修，刚发布时最好的模型只修好了 1.96%。[Terminal-Bench][terminal-bench-2026] 考的是在命令行里干活，2.0 版有 89 个任务，发布时前沿模型的得分都不到 65%。

成绩不只看模型，也看外面那层代码（harness），它决定模型能看到什么、能用什么工具。[Codex CLI][codex-cli-2026] 是 OpenAI 的。[pi][pi-coding-agent-2025] 走极简路线，不带子 agent 和计划模式，需要什么自己加。[DeepSeek Harness][deepseek-harness-2026] 的每个部分都是插件。

[George Hotz][geohot-ai-is-smarter-than-me-2026] 说，Gemini Neon 是第一个写 [GPU kernel](../../infrastructure/agents-writing-kernels/) 比他强的模型（[配图](../ai-is-smarter-than-me/) · [次日回应][geohot-get-in-losers-2026]）。

{% include refs.md %}
