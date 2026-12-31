---
layout: concept
areas: [agents]
title: 自我改进
---

AI 可以改进模型外面那层代码（[harness](../coding-agents/)），也可以加快造下一代模型的研究。

## 改进 harness

[Meta-Harness][meta-harness] 让 agent 读以前每个版本的代码、分数和运行记录，再写新版本，在 TerminalBench-2 上超过了最好的人工设计。[Darwin Gödel Machine][darwin-godel-machine-2025] 改自己的代码，把各种版本都留着继续改，SWE-bench 从 20% 升到 50%。[Live-SWE-agent][live-swe-agent-2025] 不用事先训练，一边修 bug 一边给自己写工具（[笔记](../live-swe-agent/)）。

[GEPA][gepa-2025] 只改提示词：让模型读自己的运行记录，总结教训。六个任务上平均比[强化学习](../../post-train/#reinforcement-learning)高 6%，尝试次数最少只要三十五分之一。

Andrej Karpathy 的 [autoresearch][karpathy-autoresearch-2026] 把同样的循环放到了单卡预训练研究上：人只改一份 Markdown 说明（`program.md`），agent 自己改简化的 `nanochat` 训练代码、跑五分钟、看结果决定留还是弃，整夜循环。

同样的循环也用在 [GPU kernel](../../infrastructure/agents-writing-kernels/) 和[机器人的奖励](../../robotics/#reward-design)上。

## AI 加速 AI 研究

按 METR 的测量，Anthropic 在明确定义的任务上改进模型的速度约为以前的两倍，主要是因为 AI。训练中最重要的部分，AI 还不能自己做。

- **外部测量。** [METR][metr-ai-rd-acceleration-2026] 2026 年秋天研究了 Anthropic 的内部数据，认为进展速度约为 2025 年 10 月以前的两倍，加速里大概 80% 来自 AI。
- **内部测量。** [OpenAI][openai-research-acceleration-2026] 说，在人要做 2 到 4 小时的研究任务上，它的 agent 的成功率七个月翻了一倍，到 46%。盯训练任务做得好，写推理代码还很弱。

基准测试几个月就会被做满，所以用什么尺子很重要：

- [Epoch Capabilities Index][eci-2025] 把几十个基准测试拼成一个刻度。
- [METR 的时间跨度][metr-time-horizon-2026]是模型有一半把握做完的任务有多长。它大约每 3.6 个月翻一倍，但题快不够用了，现在很不确定。
- [困惑度][perplexity-intelligence-2026]是模型预测没见过的文本有多准，由 OpenAI 的 Jakub Pachocki 提出。他希望各家实验室约定界线，困惑度是依据之一。

投资人 [Elad Gil][gil-ai-10x-2027] 预测 2027 年会是“10 倍的一年”，但这个数字背后没有测量。

{% include refs.md %}
