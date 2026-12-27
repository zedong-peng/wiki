---
layout: concept
areas: [post-train]
title: Distillation and LoRA
---

[Reinforcement learning](../reinforcement-learning/) tells a model only whether it was right, not where it went wrong. In [On-Policy Distillation][on-policy-distillation-2025], the student writes and a teacher scores every token, so the feedback is much finer.

LoRA leaves the original weights alone and trains a small set of added parameters. [LoRA Without Regret][lora-without-regret-2025] found that it does as well as training all the parameters as long as the data is not more than it can hold, and that a very small LoRA is enough for reinforcement learning.

{% include refs.md %}
