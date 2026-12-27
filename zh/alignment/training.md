---
layout: concept
areas: [alignment]
title: 对齐训练
---

[InstructGPT][instructgpt-2022] 先让人写示范教模型，再让人给几个回答排序，用排序做[强化学习](../../post-train/reinforcement-learning/)。结果 13 亿参数的 InstructGPT，比 1750 亿参数的 GPT-3 更受欢迎。

[Constitutional AI][constitutional-ai-2022] 不再靠人去标哪些回答有害。人只写一份原则，模型照着批评、修改自己的回答，再由 AI 判断哪个更好。

[Anthropic 2026 年 12 月公开的做法][anthropic-training-interventions-2026]，是每个训练阶段都做一点（[笔记](../training-interventions/)）：

- **预训练**：过滤掉 AI 做坏事的例子。
- **监督微调**：学习讲 Claude 宪法的文章，还有表现好的对话记录。
- **强化学习**：先用较长的一段练能力，再用较短的一段调行为。

第二段短是有原因的：给行为打分的也是模型，练过头，Claude 会学着讨好打分的，而不是真的变好。

{% include refs.md %}
