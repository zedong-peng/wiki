---
layout: topic
area: post-train
title: Post-Train
---

After pretraining, a model is taught to reason, to do what it is asked and to learn new things. Training its behaviour is under [Alignment](../alignment/).

## Reinforcement learning

[DeepSeek-R1][deepseek-r1-2025] showed that a model can learn to reason from reinforcement learning alone, without reasoning written by people, and that it starts to check itself and change its approach.

Whether it learns anything new is disputed. [Yue et al.][yue-rlvr-2025] had models answer the same question many times. With one try, the trained model is more often right; with many tries, the untrained one is more likely to get it right at least once. They conclude that this training teaches no new ways of reasoning and draws on what the model could already do.

[TTRL][ttrl-2025] does without correct answers: the model answers a question several times, and the most common answer is used for training.

## Distillation and LoRA

Reinforcement learning tells a model only whether it was right, not where it went wrong. In [On-Policy Distillation][on-policy-distillation-2025], the student writes and a teacher scores every token, so the feedback is much finer.

LoRA leaves the original weights alone and trains a small set of added parameters. [LoRA Without Regret][lora-without-regret-2025] found that it does as well as training all the parameters as long as the data is not more than it can hold, and that a very small LoRA is enough for reinforcement learning.

## Continual learning

Can a model keep learning after it is released? (Memory outside the weights is under [Agents](../agents/memory/).) The old worry was that learning new things erases old ones. [Lampinen][lampinen-real-problems-2026] argues that scale and pretraining have greatly reduced forgetting, and that what is missing is getting better at learning the more one learns ([notes](real-problems-of-continual-learning/)).

On forgetting, [RL's Razor][rls-razor-2025] found that at the same score on a new task, reinforcement learning forgets less than supervised fine-tuning, because it picks the solution closest to the original model. [SDFT][sdft-2026] needs no reward: the same model, shown a demonstration, acts as the teacher, and forgetting is also reduced ([notes](sdft/)).

Others let the model do more itself. [SEAL][seal-2025] has it write its own training data and decide how to update. [In-Place TTT][in-place-ttt-2026] changes a small part of the weights while reading, but resets them for the next document ([notes](in-place-ttt/)).

Which works best depends on what changes. [When Does Continual Learning Require Learning][when-cl-requires-learning-2026] compared eight methods, and none was best at everything: those that edit the prompt learn fast but get worse on later tasks, while distillation is steady but poor at updating outdated facts ([notes](when-cl-requires-learning/)).

{% include refs.md %}
