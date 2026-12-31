---
topic: post-train
ref: when-cl-requires-learning-2026
parent: post-train/continual-learning
title: When Does Continual Learning Require Learning
description: 让八种更新模型的方法经历同样的一连串变化。哪种管用，取决于变的是什么。
---

这篇论文让八种更新模型的方法经历同样的一连串变化，既看学会了什么，也看忘了什么。没有哪种方法处处都好，哪种管用取决于变的是什么：

| 变的是什么 | 管用的 |
|---|---|
| 一个接一个的新领域 | SDFT，一种[蒸馏](../#distillation-and-lora) |
| 事实 | GRPO，一种[强化学习](../#reinforcement-learning)，不过涨得不多 |
| 缓慢而嘈杂的趋势 | SDFT |
| agent 自己的操作 | 改提示的 ACE，以及普通微调（SFT） |

改提示的方法学得快，但容易冲掉以前的。压缩上下文的方法忘得少，学到的也少。

结果大多来自一个模型 Qwen3-8B。这里的 SDFT 是论文自己改的版本，结论不一定适用于[原版](../sdft/)。
