---
layout: topic
area: post-train
title: 后训练
---

预训练之后，再教模型推理、按要求做事、学新东西。管行为的部分在[对齐](../alignment/)。

## 强化学习

[DeepSeek-R1][deepseek-r1-2025] 说明，只靠强化学习，不用人写推理过程，模型也能学会推理，还会自己检查、换思路。

学到的是不是新能力，还有争议。[Yue 等人][yue-rlvr-2025]让模型把同一道题答很多遍：只答一遍时，练过的更准；答的遍数多了，没练过的反而更可能答对。他们认为，这种训练没有教会模型新的推理方式，用的还是它原来就有的能力。

[TTRL][ttrl-2025] 连标准答案都不要：同一道题答多次，把票数最多的当成答案来训练。

## 蒸馏和 LoRA

强化学习一次只告诉模型对不对，不说错在哪。[On-Policy Distillation][on-policy-distillation-2025] 让学生自己写，老师给每个 token 打分，反馈就细得多。

LoRA 不动原来的权重，只训一小组附加的参数。[LoRA Without Regret][lora-without-regret-2025] 发现，只要数据没有多到它装不下，效果和训练全部参数一样；做强化学习时，很小的 LoRA 就够了。

## 持续学习

模型上线以后，还能不能接着学？（存在权重外面的记忆见 [Agent](../agents/memory/)。）过去主要担心学了新的忘了旧的。[Lampinen][lampinen-real-problems-2026] 认为规模和预训练已经大大减轻了遗忘，真正缺的是越学越会学（[笔记](real-problems-of-continual-learning/)）。

在减少遗忘上，[RL's Razor][rls-razor-2025] 发现，新任务学得一样好时，强化学习比监督微调忘得少，因为它会选离原模型最近的解法。[SDFT][sdft-2026] 不需要奖励，让看过示范的同一个模型当老师，也能忘得少（[笔记](sdft/)）。

也有更主动的做法。[SEAL][seal-2025] 让模型自己写训练数据，自己决定怎么更新。[In-Place TTT][in-place-ttt-2026] 一边读一边改一小部分权重，不过换一篇文档就清零（[笔记](in-place-ttt/)）。

哪种好，要看变的是什么。[When Does Continual Learning Require Learning][when-cl-requires-learning-2026] 比了八种方法，没有一种全都行：改提示的学得快，但到后面的任务会变差；蒸馏比较稳，但不擅长更新过时的事实（[笔记](when-cl-requires-learning/)）。

{% include refs.md %}
