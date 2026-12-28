---
topic: post-train
ref: in-place-ttt-2026
parent: post-train/continual-learning
title: In-Place Test-Time Training
description: Lets an existing Transformer update one matrix in its MLP blocks while it reads, so part of a long document is held in weights as well as in the context.
---

In-Place TTT lets a Transformer keep learning while it reads. After each chunk of text, it takes one gradient step on a matrix that every MLP block already has, so part of a long document is held in the weights as well as in the context. Earlier methods of this kind needed a new layer and training from scratch; this one can be added to an existing model with some further training.

- **Long inputs get modestly easier.** On the RULER test, Qwen3-4B gained 2 to 4 points at 64k tokens and beyond, and little below that.
- **Nothing lasts.** The weights reset for each new document, so it does not accumulate experience. A [later comparison](../when-cl-requires-learning/) found that it neither forgot much nor learned new tasks.
