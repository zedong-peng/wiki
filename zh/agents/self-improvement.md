---
layout: concept
areas: [agents]
title: 自我改进
---

AI 可以改进模型外面那层代码（[harness](../coding-agents/)），也可以加快造下一代模型的研究。

## 改进 harness

[Meta-Harness][meta-harness] 让 agent 读以前每个版本的代码、分数和运行记录，再写新版本，在 TerminalBench-2 上超过了最好的人工设计。[Darwin Gödel Machine][darwin-godel-machine-2025] 改自己的代码，把各种版本都留着继续改，SWE-bench 从 20% 升到 50%。[Live-SWE-agent][live-swe-agent-2025] 不用事先训练，一边修 bug 一边给自己写工具（[笔记](../live-swe-agent/)）。

[GEPA][gepa-2025] 只改提示词：让模型读自己的运行记录，总结教训。六个任务上平均比[强化学习](../../post-train/reinforcement-learning/)高 6%，尝试次数最少只要三十五分之一。

同样的循环也用在 [GPU kernel](../../infrastructure/agents-writing-kernels/) 和[机器人的奖励](../../robotics/reward-design/)上。

## AI 加速 AI 研究

放到整个实验室的尺度上，问题一样：AI 有没有让 AI 研究变快？要量这个，得有一把比单个基准测试用得更久的尺子，因为基准测试几个月就会被做满。[Epoch Capabilities Index][eci-2025] 把几十个基准测试拼在一起，所有模型放到同一个刻度上，Claude 3.5 Sonnet 定为 130，GPT-5 定为 150。Anthropic 和 OpenAI 各有一个加进了内部基准的版本。

2026 年 8 月到 10 月，[METR][metr-ai-rd-acceleration-2026] 拿到了 Anthropic 的内部数据。在 Anthropic 版的指数上，它的模型的基准分数从 2025 年 10 月起的增速是之前的 1.9 倍（95% 区间 1.5 到 2.8），一年走完了以前两年的路。METR 的总体判断是，Anthropic 在明确定义的任务上改进模型的速度，大约是 2024 年 3 月到 2025 年 10 月的两倍，加速里大概 80% 来自 AI。AI 还不能自己对训练中最重要的部分做出很重大的贡献。

[OpenAI 的报告][openai-research-acceleration-2026] 从内部看到了同样的事。2026 年 3 月到 10 月，在人要做 2 到 4 小时的研究任务上，它的 agent 不靠人帮忙的成功率从 23% 升到 46%。但提升参差不齐：盯训练任务是 79%，写推理和服务代码只有 25%。在 OpenAI 版的指数上，它最好的模型 2025 年涨了约 9 分，2026 年又涨了 22 分。

[METR 的时间跨度][metr-time-horizon-2026] 指的是模型有一半把握做完的任务有多长，按人做要花的时间算。它大约每 3.6 个月翻一倍。Claude Opus 5.5 和 GPT-6 Astra 分别在 39 和 40 小时左右，但区间很宽（Opus 5.5 是 12 到 1253 小时），因为题快不够用了，METR 又加了一套更长的任务。

OpenAI 首席科学家 [Jakub Pachocki][perplexity-intelligence-2026] 提出另一把尺子：困惑度，也就是模型预测没见过的文本有多准，它反映的是[预训练](../../pretrain/scale/)的进展。在 OpenAI 内部代码上，GPT-3.5 的对数困惑度约 0.99，GPT-4 约 0.91，现在 OpenAI 的模型已经低于 0.8。他提议各家实验室按困惑度和其他指标约定一条线，在理解和监控 AI 行为的能力达到某个具体里程碑之前（比如做出思维链监控的下一代），谁都不越过。

投资人 [Elad Gil][gil-ai-10x-2027] 没有拿新的测量，预测 2027 年会是 10 倍的一年。他的理由：能力按指数增长，理解和采用却是线性传播的，所以前沿实验室比湾区其他做 AI 的领先约半年，湾区 AI 比整个科技行业领先半年，科技行业又比其他人领先一年以上；工作正在从单个 agent 变成成群的 agent，比如 OpenAI 用了约一万个 agent 并行做 Navier–Stokes；弱形式的递归自我改进已经出现，每一代模型承担更多造下一代的工作。他说的 10 倍没有对应任何度量；上面 METR 测出来的是约两倍。

{% include refs.md %}
