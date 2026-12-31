---
layout: concept
areas: [agents]
title: 编程 agent
---

[SWE-bench][swebench-2024] 从 12 个 Python 项目里收集了 2294 个真实的 GitHub 问题，让模型去修，刚发布时最好的模型只修好了 1.96%。[Terminal-Bench][terminal-bench-2026] 考的是在命令行里干活，2.0 版有 89 个任务，发布时前沿模型的得分都不到 65%。

成绩不只看模型，也看外面那层代码（harness），它决定模型能看到什么、能用什么工具。[Codex CLI][codex-cli-2026] 是 OpenAI 的。[pi][pi-coding-agent-2025] 走极简路线，不带子 agent 和计划模式，需要什么自己加。[DeepSeek Harness][deepseek-harness-2026] 的每个部分都是插件。[Freehand][freehand-2026] 把极简推到更远：只给模型一个 shell、自己的记忆和一个计量表，在全部 11 个前沿模型设定上都胜过各自官方一厂 harness（Codex、Claude Code、Gemini CLI），平均高 5.1 分且成本降 45%；但换用弱模型时，仍是一厂 harness 更强。

harness 的每个部分都假设了一件模型自己做不到的事，[模型变强，假设就会过时][anthropic-harness-design-2026]。所以换了新模型，可以试着一次去掉一个部分。针对 Claude 5 系列模型，Anthropic [删掉了 Claude Code 80% 以上的系统提示词][anthropic-context-rules-2026]，在自己的编程评测上没有测出下降；Claude Code 的作者也[希望 harness 越来越简单][cherny-lesse-interview-2026]（[笔记](../cherny-lesse-interview/)）。

[George Hotz][geohot-ai-is-smarter-than-me-2026] 说，Gemini Neon 是第一个写 [GPU kernel](../../infrastructure/agents-writing-kernels/) 比他强的模型（[配图](../ai-is-smarter-than-me/) · [次日回应][geohot-get-in-losers-2026]）。

{% include refs.md %}
