---
topic: post-train
ref: in-place-ttt-2026
parent: post-train/continual-learning
title: In-Place Test-Time Training
description: Lets an existing Transformer update one matrix in its MLP blocks while it reads, so part of a long document is held in weights as well as in the context.
---

## Background

Test-time training (TTT) gives a model a small set of "fast weights" that change as it reads. Earlier versions put them in a new kind of layer that replaced attention. That meant training a model from scratch, updating token by token or in small chunks, and teaching the fast weights to reconstruct the current token, which is not what a language model is for.

## How it works

- **No new layer.** The fast weights are the last projection matrix of each gated MLP block, which every Transformer already has. Attention and the other weights stay as they are, so an existing checkpoint can be used.
- **Update by chunk.** The model reads a chunk with its current fast weights, then takes one gradient step on that chunk. Because attention still handles fine-grained mixing, chunks can be large; 512 to 1,024 tokens worked best.
- **Predict what comes next.** The update target is built from the embeddings of the following tokens within the chunk, so the weights store what helps prediction.

The updates are sums, so all chunks can be computed in parallel. At a document boundary the fast weights go back to their pretrained values.

## Results

Qwen3-4B-Base, with and without the method, after the same extra training of about 35B tokens. Average accuracy (%) on RULER, a long-context test:

| Context | 4k | 8k | 16k | 32k | 64k | 128k | 256k |
|---|---|---|---|---|---|---|---|
| Baseline | 96.6 | 94.1 | 92.1 | 88.7 | 74.3 | 74.8 | 41.7 |
| In-Place TTT | 96.1 | 95.6 | 92.7 | 89.3 | 78.7 | 77.0 | 43.9 |

The 256k column goes beyond the 128k used in training. LLaMA-3.1-8B and Qwen3-14B also improved at every length tested, by 2.1 and 2.7 points at 64k.

In 4B models trained from scratch, the full-attention model went from 6.58 to 19.99 on RULER at 16k. The authors report negligible cost in speed and memory.

## Limits

- **Nothing lasts.** The weights reset between documents, so this helps with long inputs and does not accumulate experience.
- **It still needs training.** The method was added through continued training, not switched on in a finished model.
- **The gains are modest** on the pretrained models: 2 to 4 points at 64k and beyond.
- The tests are language modelling, long-context retrieval and common-sense questions. No agent tasks were tried.

A later comparison found it [neither forgot much nor learned new tasks](../when-cl-requires-learning/), as expected from the reset.
