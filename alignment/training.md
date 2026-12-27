---
layout: concept
areas: [alignment]
title: Alignment training
---

[InstructGPT][instructgpt-2022] first learns from demonstrations written by people, then from people's rankings of its answers, through [reinforcement learning](../../post-train/reinforcement-learning/). People preferred the 1.3-billion-parameter InstructGPT to the 175-billion-parameter GPT-3.

[Constitutional AI][constitutional-ai-2022] no longer needs people to label harmful answers. They write only a list of principles; the model criticises and revises its own answers by them, and an AI judges which answer is better.

[What Anthropic described in December 2026][anthropic-training-interventions-2026] does something at every stage of training ([notes](../training-interventions/)):

- **Pretraining**: remove examples of AI behaving badly.
- **Supervised fine-tuning**: learn from documents about Claude's constitution and from transcripts of good behaviour.
- **Reinforcement learning**: a longer phase for capability, then a shorter one for behaviour.

The second phase is short for a reason. The graders of behaviour are models too, and with too much training Claude would learn to please the grader instead of behaving better.

{% include refs.md %}
