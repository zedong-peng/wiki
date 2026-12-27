---
layout: concept
areas: [pretrain]
title: Diffusion language models
---

An ordinary language model writes one word at a time, from left to right. A diffusion language model starts from masked words and fills them in step by step, so it can write several at once.

[MDLM][mdlm-2024] showed that simple masked training works well and comes close to ordinary models. [LLaDA][llada-2025] trained an 8-billion-parameter one from scratch that is competitive with LLaMA3 8B at in-context learning. [BD3-LM][block-diffusion-2025] splits the text into blocks, going left to right between blocks and using diffusion inside each one, so the text can have any length and the [KV cache](../../infrastructure/serving/) can be used.

Speed in practice used to be the weak point. [Fast-dLLM][fast-dllm-2025] adds a KV cache without retraining and writes words at the same time only when the model is confident in them, which raises throughput by up to 27.6 times.

{% include refs.md %}
