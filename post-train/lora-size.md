---
topic: post-train
ref: engram-lora-size-2026
parent: post-train/distillation-and-lora
title: Predicting LoRA size for any dataset
description: Measures a dataset and a LoRA adapter in the same unit, bits, to predict the smallest rank that can hold the dataset.
---

[LoRA](../distillation-and-lora/) falls behind full fine-tuning once the data is more than the adapter can hold. This post predicts how large the adapter must be by measuring both in bits: a dataset's size is the number of bits it takes under the base model, and an adapter's capacity is the number of bits it can store.

- **How to use it.** Measure a capacity curve for the model once, by training adapters on text of known size. Then read off the smallest rank that holds the dataset.
- **How well it works.** The authors report errors within 5%, but in their own figure only 5 of 15 settings are that close. The largest gap is 47%, and most predictions are too large, which is the safer side.
- **Learning costs memory.** In every setting, the model [forgot](../continual-learning/) about as many bits as it learned.

It was tested on one small model, Qwen3.5-0.8B, and "holding" a dataset means storing its text, not doing well on a task.
