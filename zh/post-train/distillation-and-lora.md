---
layout: concept
areas: [post-train]
title: 蒸馏和 LoRA
---

[强化学习](../reinforcement-learning/)一次只告诉模型对不对，不说错在哪。[On-Policy Distillation][on-policy-distillation-2025] 让学生自己写，老师给每个 token 打分，反馈就细得多。

LoRA 不动原来的权重，只训一小组附加的参数。[LoRA Without Regret][lora-without-regret-2025] 发现，只要数据没有多到它装不下，效果和训练全部参数一样；做强化学习时，很小的 LoRA 就够了。[Engram][engram-lora-size-2026] 预测这个大小：把数据集和 adapter 都用比特来量，在 Qwen3.5-0.8B 上从实测的容量曲线读出装得下数据集的最小 rank（[笔记](../lora-size/)）。

{% include refs.md %}
