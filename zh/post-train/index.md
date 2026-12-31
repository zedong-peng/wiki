---
layout: topic
area: post-train
title: 后训练
---

预训练之后，再教模型推理、按要求做事、持续学新东西。管行为的部分在[对齐](../alignment/#alignment-training)。

## 强化学习 {#reinforcement-learning}

[DeepSeek-R1][deepseek-r1-2025] 说明，只靠强化学习，不用人写推理过程，模型也能学会推理，还会自己检查、换思路。

学到的是不是新能力，还有争议。[Yue 等人][yue-rlvr-2025]让模型把同一道题答很多遍：只答一遍时，练过的更准；答的遍数多了，没练过的反而更可能答对。他们认为，这种训练没有教会模型新的推理方式，用的还是它原来就有的能力。

[TTRL][ttrl-2025] 连标准答案都不要：同一道题答多次，把票数最多的当成答案来训练。

[MaxRL][maxrl-2026] 把二值奖励强化学习写成成功条件分布下的最大似然梯度，在 $T=1$（REINFORCE）与 $T\to\infty$（最大似然）之间插值，并给出 $N$ 个样本对 $N$ 阶截断目标无偏的估计量。把整条流程串起来，Amazon 的 [Rufus-Air][rufus-air-2026] 公开了在 GLM-4.5-Air-Base 上完全基于开源组件和公开数据的八阶段串行后训练配方（SFT、推理/代码/指令 RL、三类 Agent 阶段与 RLHF），按奖励可靠性从硬可验证排到软评委，不靠私有教师模型即超过官方后训练版。

## 蒸馏和 LoRA {#distillation-and-lora}

[强化学习](#reinforcement-learning)一次只告诉模型对不对，不说错在哪。[On-Policy Distillation][on-policy-distillation-2025] 让学生自己写，老师给每个 token 打分，反馈就细得多。

LoRA 不动原来的权重，只训一小组附加的参数。[LoRA Without Regret][lora-without-regret-2025] 发现，只要数据没有多到它装不下，效果和训练全部参数一样；做强化学习时，很小的 LoRA 就够了。[Engram][engram-lora-size-2026] 预测这个大小：把数据集和 adapter 都用比特来量，在 Qwen3.5-0.8B 上从实测的容量曲线读出装得下数据集的最小 rank（[笔记](lora-size/)）。

## 持续学习 {#continual-learning}

模型上线后继续学新东西、尽量少忘旧能力、甚至越学越会学，见[持续学习](continual-learning/)；存在权重外面的记忆见[上下文和记忆](../agents/memory/)。

{% include refs.md %}
