---
layout: concept
areas: [post-train]
title: Reinforcement learning
---

[DeepSeek-R1][deepseek-r1-2025] showed that a model can learn to reason from reinforcement learning alone, without reasoning written by people, and that it starts to check itself and change its approach.

Whether it learns anything new is disputed. [Yue et al.][yue-rlvr-2025] had models answer the same question many times. With one try, the trained model is more often right; with many tries, the untrained one is more likely to get it right at least once. They conclude that this training teaches no new ways of reasoning and draws on what the model could already do.

[TTRL][ttrl-2025] does without correct answers: the model answers a question several times, and the most common answer is used for training.

{% include refs.md %}
