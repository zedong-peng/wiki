---
layout: concept
areas: [post-train]
title: Continual learning
---

Can a model keep learning after it is released? (Memory outside the weights is under [Context and memory](../../agents/memory/).) The old worry was that learning new things erases old ones. [Lampinen][lampinen-real-problems-2026] argues that scale and pretraining have greatly reduced forgetting, and that what is missing is getting better at learning the more one learns ([notes](../real-problems-of-continual-learning/)).

On forgetting, [RL's Razor][rls-razor-2025] found that at the same score on a new task, [reinforcement learning](../#reinforcement-learning) forgets less than supervised fine-tuning, because it picks the solution closest to the original model. [SDFT][sdft-2026] needs no reward: the same model, shown a demonstration, acts as the teacher, and forgetting is also reduced ([notes](../sdft/)).

Others let the model do more itself. [SEAL][seal-2025] has it write its own training data and decide how to update. [TTT-E2E][ttt-e2e-2025] treats long-context modeling as continual learning in a standard sliding-window Transformer—compressing context into weights via next-token prediction at test time with a meta-learned initialization—matching full-attention scaling on 3B models while running 2.7× faster at 128K context. [In-Place TTT][in-place-ttt-2026] changes a small part of the weights while reading, but resets them for the next document ([notes](../in-place-ttt/)).

Which works best depends on what changes. [When Does Continual Learning Require Learning][when-cl-requires-learning-2026] compared eight methods, and none was best at everything: those that edit the prompt learn fast but get worse on later tasks, while [distillation](../#distillation-and-lora) is steady but poor at updating outdated facts ([notes](../when-cl-requires-learning/)).

{% include refs.md %}
