---
topic: post-train
ref: in-place-ttt-2026
parent: post-train/continual-learning
title: In-Place Test-Time Training
description: 让现有的 Transformer 一边读一边更新 MLP 里的一个矩阵，长文档的内容除了放在上下文里，也有一部分存进权重。
---

In-Place TTT 让 Transformer 一边读一边学。每读完一块文字，就对 MLP 里本来就有的一个矩阵做一步梯度更新，所以长文档的内容除了放在上下文里，也有一部分存进权重。以前的同类方法要加新的层、从头训练；这个方法可以加到现成的模型上，再继续训练一段就行。

- **读长文稍微好一些。** 在 RULER 测试上，Qwen3-4B 在 64k token 及以上高 2 到 4 个点，更短时差别不大。
- **学到的留不下来。** 换文档就重置，所以不能积累经验。[后来的一篇对比](../when-cl-requires-learning/)发现，它不怎么忘，也学不会新任务。
