---
topic: post-train
ref: lampinen-real-problems-2026
parent: post-train/continual-learning
title: What are the real problems of continual learning?
description: Andrew Lampinen 认为，遗忘已经不是主要障碍，模型缺的是越学越会学。
---

几十年来，持续学习主要是在对付遗忘。Lampinen 认为，规模和预训练已经大大减轻了这个问题：如果大模型忘得像小模型那么厉害，分阶段训练根本走不通。

真正缺的是**越学越会学**。数学家懂了几百个概念，学下一个会更快。语言模型练过的任务多得多，学新领域却没有这么高效。

他看到两条路，没有说哪条对：

1. **把现有的办法组合起来**：让模型记笔记、查资料，再把有用的蒸馏进权重，[SDFT](../sdft/) 这类工作就在做这件事。
2. **去掉边界**，不再区分上下文里的学习和权重里的学习。

这是一篇观点文章，不是实验研究。
