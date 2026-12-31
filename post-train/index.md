---
layout: topic
area: post-train
title: Post-Train
---

After pretraining, a model is taught to reason, to do what it is asked and to keep learning. Training its behaviour is under [Alignment](../alignment/#alignment-training).

## Reinforcement learning {#reinforcement-learning}

[DeepSeek-R1][deepseek-r1-2025] showed that a model can learn to reason from reinforcement learning alone, without reasoning written by people, and that it starts to check itself and change its approach.

Whether it learns anything new is disputed. [Yue et al.][yue-rlvr-2025] had models answer the same question many times. With one try, the trained model is more often right; with many tries, the untrained one is more likely to get it right at least once. They conclude that this training teaches no new ways of reasoning and draws on what the model could already do.

[TTRL][ttrl-2025] does without correct answers: the model answers a question several times, and the most common answer is used for training.

[MaxRL][maxrl-2026] reformulates binary-reward RL as maximum likelihood over successful rollouts, interpolating from REINFORCE ($T=1$) to maximum likelihood ($T\to\infty$) with an unbiased $N$-sample estimator for the $N$-th order truncated objective. Putting a full pipeline together, Amazon's [Rufus-Air][rufus-air-2026] documents an eight-stage serial recipe on GLM-4.5-Air-Base (SFT, reasoning/coding/instruction RL, three agent stages, then RLHF) built on open components and public data without a proprietary teacher, ordering stages from hard verifiable rewards to softer judges and surpassing the official post-trained release.

## Distillation and LoRA {#distillation-and-lora}

[Reinforcement learning](#reinforcement-learning) tells a model only whether it was right, not where it went wrong. In [On-Policy Distillation][on-policy-distillation-2025], the student writes and a teacher scores every token, so the feedback is much finer.

LoRA leaves the original weights alone and trains a small set of added parameters. [LoRA Without Regret][lora-without-regret-2025] found that it does as well as training all the parameters as long as the data is not more than it can hold, and that a very small LoRA is enough for reinforcement learning. [Engram][engram-lora-size-2026] predicts that size: it measures the dataset and the adapter in the same unit, bits, and on Qwen3.5-0.8B reads the smallest rank that holds a dataset off a measured capacity curve ([notes](lora-size/)).

## Continual learning {#continual-learning}

Keeping a model learning after release—without erasing old capabilities, and ideally getting better at learning over time—has its own page on [continual learning](continual-learning/). Memory stored outside the weights is under [Context and memory](../agents/memory/).

{% include refs.md %}
