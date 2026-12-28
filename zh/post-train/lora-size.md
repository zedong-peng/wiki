---
topic: post-train
ref: engram-lora-size-2026
parent: post-train/distillation-and-lora
title: Predicting LoRA size for any dataset
description: 把数据集和 LoRA adapter 都用比特来量，预测装得下这个数据集的最小 rank。
---

数据一多到 adapter 装不下，[LoRA](../distillation-and-lora/) 就不如全参数微调。这篇文章用比特来量两边，预测 adapter 要多大：数据集的大小是它在基座模型下要用的比特数，adapter 的容量是它能存下的比特数。

- **怎么用。** 先用大小已知的文字训练 adapter，给模型测一次容量曲线，再从曲线上读出装得下数据集的最小 rank。
- **准不准。** 作者报告误差在 5% 以内，但他们自己的图里，15 组设置只有 5 组这么准，最大差 47%。多数预测偏大，这是比较安全的方向。
- **学多少，忘多少。** 在所有设置里，模型[忘掉](../continual-learning/)的比特数和学到的差不多。

只在一个小模型 Qwen3.5-0.8B 上测过；“装下”指的是存下文字，不是任务做得好。
