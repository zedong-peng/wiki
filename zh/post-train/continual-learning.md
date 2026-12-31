---
layout: concept
areas: [post-train]
title: 持续学习
---

模型上线以后，还能不能接着学？（存在权重外面的记忆见[上下文和记忆](../../agents/memory/)。）过去主要担心学了新的忘了旧的。[Lampinen][lampinen-real-problems-2026] 认为规模和预训练已经大大减轻了遗忘，真正缺的是越学越会学（[笔记](../real-problems-of-continual-learning/)）。

在减少遗忘上，[RL's Razor][rls-razor-2025] 发现，新任务学得一样好时，[强化学习](../#reinforcement-learning)比监督微调忘得少，因为它会选离原模型最近的解法。[SDFT][sdft-2026] 不需要奖励，让看过示范的同一个模型当老师，也能忘得少（[笔记](../sdft/)）。

也有更主动的做法。[SEAL][seal-2025] 让模型自己写训练数据，自己决定怎么更新。[TTT-E2E][ttt-e2e-2025] 把长上下文建模直接当作持续学习来做：在标准滑动窗口 Transformer 上，推理期靠预测下一个词把上下文压进权重、训练期用元学习学初始点；3B 模型上长上下文随长度扩展的曲线追平全注意力，128K 时快 2.7 倍。[In-Place TTT][in-place-ttt-2026] 一边读一边改一小部分权重，不过换一篇文档就清零（[笔记](../in-place-ttt/)）。

哪种好，要看变的是什么。[When Does Continual Learning Require Learning][when-cl-requires-learning-2026] 比了八种方法，没有一种全都行：改提示的学得快，但到后面的任务会变差；[蒸馏](../#distillation-and-lora)比较稳，但不擅长更新过时的事实（[笔记](../when-cl-requires-learning/)）。

{% include refs.md %}
