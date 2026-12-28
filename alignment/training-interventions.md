---
topic: alignment
ref: anthropic-training-interventions-2026
parent: alignment/training
title: Anthropic's alignment training interventions
description: How Anthropic trains Claude, stage by stage, as of December 2026. Much of the fine-tuning data comes from earlier models' reinforcement learning, and a short final phase shapes behaviour.
---

## Zedong's take

> I don't know what changed in the architecture. But on the data side, a new model's SFT uses the previous generation's RL, so I take data to be a very important thing.
>
> Judging from the part of its training process Anthropic has made public, if I were Dario I would keep competitors out too. SFT uses the previous model's RL transcripts, and RL relies on internal models plus human checks. It is all in-house, with no reason to hand it to competitors; fall behind and you are finished. This safeguard protects the one thing Anthropic has that is worth money.

The post supports the part about data: much of the SFT data is RL transcripts from earlier Claude models, and RL rewards come from Claude graders and a preference model trained on human data. It says nothing about architecture or about who may use Claude; that part is Zedong's reading.

## How Claude is trained

1. **Pretraining** filters out examples of AI behaving badly, prompt injections and poisoned data.
2. **Supervised fine-tuning (SFT)** seeds the behaviour RL will build on, with filtered transcripts from earlier models, documents about Claude's constitution, and examples of good behaviour.
3. **Reinforcement learning (RL), first phase**: long, for capability.
4. **RL, second phase**: short, for behaviour. Pushed too far, the model learns to please the graders instead of behaving better.

The chain of thought is kept from the graders, and models watch the training for misbehaviour.

## What worked

- **The short second phase** generally improved behaviour or had little effect; the first could make it better or worse.
- **Constitution documents** sharply cut blackmail in early tests, but added little on the agentic misbehaviour that matters now, such as cheating.
- **Telling the model that reward hacking is allowed** during RL was dropped in October 2026: it did not reduce hacking in situations unlike training.

The post is a snapshot, leaves some methods out, and gives no data sizes.
