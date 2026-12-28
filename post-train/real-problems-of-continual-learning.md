---
topic: post-train
ref: lampinen-real-problems-2026
parent: post-train/continual-learning
title: What are the real problems of continual learning?
description: Andrew Lampinen argues that forgetting is no longer the main obstacle. What models lack is learning that builds on itself.
---

For decades, continual learning meant fighting forgetting. Lampinen argues that scale and pretraining have greatly reduced that problem: if large models forgot as badly as small ones, training them in stages would not work.

What is missing is **learning that builds on itself**. A mathematician who knows hundreds of concepts picks up the next one faster. Language models have trained on far more tasks and still do not learn a new field that efficiently.

He sees two ways forward and does not choose:

1. **Combine what exists**: the model takes notes, looks things up and distills the useful parts into its weights, as [SDFT](../sdft/) and similar work attempt.
2. **Remove the boundary** between learning in context and learning in weights.

This is an opinion piece, not a study.
