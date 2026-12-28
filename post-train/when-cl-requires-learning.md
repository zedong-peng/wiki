---
topic: post-train
ref: when-cl-requires-learning-2026
parent: post-train/continual-learning
title: When Does Continual Learning Require Learning
description: Runs eight ways of updating a model through the same sequence of changes. Which one works depends on what changed.
---

The paper runs eight ways of updating a model through the same sequence of changes, and tests both what is learned and what is forgotten. No method wins everywhere; what works depends on what changed:

| What changed | What worked |
|---|---|
| New domains, one after another | SDFT, a form of [distillation](../distillation-and-lora/) |
| Facts | GRPO, a form of [reinforcement learning](../reinforcement-learning/), though its gains were small |
| A slow, noisy trend | SDFT |
| The agent's own actions | ACE, which edits the prompt, and plain fine-tuning (SFT) |

Prompt methods learn fast but tend to overwrite what came before. Methods that compress the context forget little and learn little.

Most results come from one model, Qwen3-8B. The SDFT here is the paper's own variant, so its results may not hold for [the original](../sdft/).
