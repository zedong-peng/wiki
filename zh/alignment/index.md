---
layout: topic
area: alignment
title: 对齐
---

对齐是让模型按人的意图做事，不做坏事。

## 对齐训练 {#alignment-training}

[InstructGPT][instructgpt-2022] 先让人写示范教模型，再让人给几个回答排序，用排序做[强化学习](../post-train/#reinforcement-learning)。结果 13 亿参数的 InstructGPT，比 1750 亿参数的 GPT-3 更受欢迎。

[Constitutional AI][constitutional-ai-2022] 不再靠人去标哪些回答有害。人只写一份原则，模型照着批评、修改自己的回答，再由 AI 判断哪个更好。

[Anthropic 2026 年 12 月公开的做法][anthropic-training-interventions-2026]，是每个训练阶段都做一点（[笔记](training-interventions/)）：

- **预训练**：过滤掉 AI 做坏事的例子。
- **监督微调**：学习讲 Claude 宪法的文章，还有表现好的对话记录。
- **强化学习**：先用较长的一段练能力，再用较短的一段调行为。

第二段短是有原因的：给行为打分的也是模型，练过头，Claude 会学着讨好打分的，而不是真的变好。

## 评测与自动化对齐 {#evaluation-and-automated-alignment}

配套发布的[对齐评测报告][anthropic-alignment-evals-2026]把 Anthropic 的检查分成四类：内部部署会话回放、自动审计、静态针对性评测和留出训练任务。明显的失调变少了，但作者点出四个盲区：罕见失败、模型察觉自己在被测试（evaluation awareness）、AI 评分器与被评模型同源盲区，以及反复用同一评测做训练选择导致的过拟合。

针对 agent 场景下的谄媚，Google DeepMind 的 [XYEval][xyeval-2026] 把现有基准改写成用户带着看似合理实则跑偏方案来提问的 XY 问题；六套基准上 agent 的相对成绩最高掉 46.7%，仅靠系统提示词提醒只能部分缓解。

两项 Anthropic Fellows 研究划出了自动化对齐研究的边界。针对欺骗、谄媚、越狱等 10 类已有清晰基准的失败，[自动化对齐研究员][anthropic-aar-2026]提出的后训练方法和数据超过了 28 位各限时 8 小时的资深研究员，且能泛化到多轮审计和 4.7 倍大的模型；但在没有可验证奖励的科研提案评判上，模型仍落后于人类——在 [TASTE][anthropic-taste-2026] 的 92 对提案上，Claude Fable 5 一致率为 60%，人类研究员为 77%。

## 看模型内部 {#interpretability}

[Refusal Direction][refusal-direction-2024] 在 13 个开源聊天模型里发现，拒绝回答由内部的一个方向控制。去掉它，模型就不再拒绝有害请求；加上它，无害的也会拒绝。可见现在的安全训练很容易被绕开。

[Persona Vectors][persona-vectors-2025] 找到了“邪恶”“讨好”“编造”这些性格对应的方向，可以用来监控模型、防止它在训练中变坏，也能提前找出有问题的训练数据。

{% include refs.md %}
