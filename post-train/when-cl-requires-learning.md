---
topic: post-train
ref: when-cl-requires-learning-2026
parent: post-train/continual-learning
title: When Does Continual Learning Require Learning
description: Runs eight ways of updating a model through the same sequence of changes. Which one works depends on what changed.
---

## Background

Methods for keeping a model up to date are usually tested in their own way: prompt methods on few-shot tasks, weight updates on fine-tuning tasks. This paper puts them under one protocol. Training comes in stages, each method gets a fixed budget per stage, and after every stage the model is tested on all stages, so both learning and forgetting show.

## What was compared

| Kind | Methods | What changes |
|---|---|---|
| Prompt | GEPA, ACE | The instructions or a running playbook |
| Supervised | SFT, SDFT | All weights |
| Reinforcement learning | GRPO, SDPO | All weights |
| Context compression | Cartridges, In-Place TTT | A small add-on, or weights reset after each input |

The main experiments use Qwen3-8B with thinking off.

## Results

| What changed | What worked | What did not |
|---|---|---|
| **New domains** (tool use, then finance, then biology) | SDFT, the only method to end at or above its starting score on all three | GEPA gained almost 40 points on finance, then lost nearly all of it in the next stage |
| **Facts** (monthly Wikipedia changes) | GRPO, the only weight method whose gains on new facts did not cost stable ones; the gains were small, 1.6 points on average | GEPA learned most new facts but overwrote stable ones; SDFT's score on stable facts fell from about 0.30 to 0.15 |
| **A slow, noisy trend** (stock moves after annual reports, 2015 to 2020) | SDFT reached about 0.62 on future years; Cartridges held at 0.55 to 0.58 | GRPO and the prompt methods got worse on future years |
| **The agent's own actions** (chained tasks in a mail app) | ACE and SFT both beat the untrained model at every chain length | Success still fell as chains grew |

The two compression methods forgot little and learned little.

The authors conclude that continual learning is not one ability. The kind of change decides whether the update has to go into the weights or can stay in the prompt.

## Limits

- **One main model.** The authors say the ranking may differ for larger models or with thinking on.
- **SDFT and SDPO are the paper's own variants.** SDFT's teacher here is the model from the previous stage, while [the original](../sdft/) shows the teacher an example. SDPO is described as sequential DPO, although the paper it cites is a self-distillation method. Results for either should not be read as results for the original.
- **The agent test mixes setups.** ACE ran on a 32B model and SFT on the 8B one, which learned from a stronger agent's successful runs and not from its own.
