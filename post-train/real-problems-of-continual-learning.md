---
topic: post-train
ref: lampinen-real-problems-2026
parent: post-train/continual-learning
title: What are the real problems of continual learning?
description: Andrew Lampinen argues that forgetting is no longer the main obstacle. What models lack is learning that builds on itself.
---

## The argument

Continual learning is the ability to keep improving over a lifetime. For decades the field worked mainly on catastrophic forgetting, where learning a new task ruins an old one, and more recently on loss of plasticity, where earlier learning makes later learning harder.

Lampinen thinks scale and pretraining have greatly reduced both, though not removed them. Large models go through pretraining, fine-tuning and reinforcement learning on very different data. If they forgot as badly as small networks do, that pipeline would not work.

The weak point is **positive transfer**. A mathematician who has learned hundreds of concepts picks up the next one faster, and may understand the old ones better for it. Language models have trained on a huge number of tasks and still do not learn a new field as efficiently or reliably as that should allow. They can often learn a task within a context, but there is no general recipe for carrying it beyond.

## Two ways forward

1. **Combine what exists.** Let the model write notes, look things up and distill the useful parts back into its weights. The obstacle may be mostly practical, such as the cost of updating weights often or separately for each user.
2. **Remove the boundary.** Today, learning in context and learning in weights are two separate systems. In brains, learning systems overlap across timescales. Something similar may be needed.

He does not say which is right.

## How to read it

This is an opinion piece with links to research, not a study. In a footnote he adds that continual learning may not be necessary for any particular goal, since models have already reached new results without it.

The first route is close to what [SDFT](../sdft/) and similar work attempt.
