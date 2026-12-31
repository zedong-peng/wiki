---
layout: topic
area: pretrain
title: Pretrain
---

Pretraining has a model read a large amount of text and learn to predict the next word.

## Scale {#scale}

[Scaling Laws][scaling-laws-2020] found that prediction error falls in a regular way as the model, the data and the compute grow, while the width and depth of the network matter little. So for a given amount of compute, one can work out how large the model and the data should be.

[DeepSeek-V3][deepseek-v3-2024] is a large model whose training was described in detail: 671 billion parameters, of which 37 billion are used for each token, 14.8 trillion tokens of text, and about 2.79 million H800 GPU hours for the whole training.

## Architecture {#architecture}

Attention in a Transformer lets every word look at all the words before it, so long texts are slow. One alternative keeps what has been read in a state. [Mamba][mamba-2023] decides from the current word what to keep and what to forget, and its cost grows only linearly with length; the 3-billion-parameter version matches Transformers twice its size. [Gated DeltaNet][gated-deltanet-2025] combines two ways to change the state, one that clears it quickly and one that edits a single item, and beats Mamba2 on several benchmarks.

[mHC][mhc-2025] changes the residual connections. Making them wider and more varied helps, but training becomes unstable and hard to scale; mHC constrains the connections to fix this.

DeepSeek's [Engram][engram-2026] adds conditional memory alongside MoE's conditional computation through $O(1)$ modernised N-gram lookup tables. Under a U-shaped allocation law between MoE and Engram, a 27B model beats an iso-parameter, iso-FLOPs MoE baseline not just on knowledge (MMLU +3.4) but even more on reasoning (BBH +5.0) and long-context retrieval (Multi-Query NIAH from 84.2 to 97.0), while deterministic addressing lets tables be prefetched from host RAM.

## Diffusion language models {#diffusion-language-models}

An ordinary language model writes one word at a time, from left to right. A diffusion language model starts from masked words and fills them in step by step, so it can write several at once.

[MDLM][mdlm-2024] showed that simple masked training works well and comes close to ordinary models. [LLaDA][llada-2025] trained an 8-billion-parameter one from scratch that is competitive with LLaMA3 8B at in-context learning. [BD3-LM][block-diffusion-2025] splits the text into blocks, going left to right between blocks and using diffusion inside each one, so the text can have any length and the [KV cache](../infrastructure/#serving) can be used.

Speed in practice used to be the weak point. [Fast-dLLM][fast-dllm-2025] adds a KV cache without retraining and writes words at the same time only when the model is confident in them, which raises throughput by up to 27.6 times.

## Agentic pretraining {#agentic-pretraining}

[SWE-PreTrain][swe-pretrain-2026] trains small models from scratch at 32K context only on [coding-agent](../agents/coding-agents/) traces, with no general pretraining or teacher. On a 91-task subset of SWE-bench Verified, a 22.8M non-embedding model solves 3 tasks and a 905M model solves 34; online RL raises a 341M model from 29.5% to 46.0% pass@1, mainly by getting it to finish and leave a patch.

{% include refs.md %}
