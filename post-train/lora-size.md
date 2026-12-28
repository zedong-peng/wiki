---
topic: post-train
ref: engram-lora-size-2026
parent: post-train/distillation-and-lora
title: Predicting LoRA size for any dataset
description: Measures a dataset and a LoRA adapter in the same unit, bits, to predict the smallest rank that can hold the dataset.
---

## Background

LoRA falls behind full fine-tuning once the data is more than the adapter can hold ([Distillation and LoRA](../distillation-and-lora/)), but how much a given rank holds has not been known. The post's idea: a language model is also a compressor, and the bits a text takes under the model are its negative log-likelihood. So the dataset and the adapter can be measured in the same unit, and the rank a dataset needs follows from how many bits it takes under the base model.

## How it works

- **One matrix, in theory.** For an m×n weight matrix, a rank-r adapter stores about C(r) ≈ (1/(2 ln 2)) E[σ₁(Z)² + … + σᵣ(Z)²] bits, where σᵢ(Z) are the singular values of an m×n matrix Z with independent standard normal entries. Capacity grows about linearly at low rank, then levels off, reaching mn/(2 ln 2) bits at full rank. For the 512×1024 value projection of Qwen3.5-0.8B, that is 1.3 to 1.4 bits per parameter at low rank and 0.48 at full rank, so unlike full fine-tuning, LoRA stores less per parameter as its rank grows. Adapters trained on that matrix stored what the formula predicts at every rank.
- **Whole models, measured.** Adapting many layers together stores more than the sum of the parts: 1.5 bits per parameter for one layer, 3.3 for 24 layers. The theory does not cover this, so capacity is measured instead. Arithmetic coding run in reverse turns N random bits into text that takes exactly N bits under the base model, and adapters trained on such text give a capacity curve over rank.
- **Real datasets.** The context is extended to 2M tokens with YaRN, and a dataset's size is its bits under the base model, summed over 2M-token windows if it is longer. The predicted rank is read off the capacity curve. The measured rank is the smallest that stores 95% of the dataset, found by training at ranks from half to twice the prediction.

## Results

- **Rank.** The authors report predicting the rank within 5%. Their figure has 15 dataset settings, with the adapter on the last MLP layer or on every linear layer: 5 are within 5%, the largest gap is 47%, and 13 predictions are too large rather than too small.
- **Forgetting**, the old worry of [continual learning](../continual-learning/). In every setting, the model lost about as many bits of what it knew, measured on fresh samples from the base model, as it learned from the new data, and sometimes more.

## Limits

- Every experiment uses one model, Qwen3.5-0.8B.
- Capacities are extrapolated to unlimited training from curves fitted to runs of 1,000 steps or more. With 16,000 steps, the 24-layer adapter above stored 2.85 bits per parameter, not 3.3.
- "Fitting" a dataset means storing its bits; the post does not test how the adapted model then does on a task.
