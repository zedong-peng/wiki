---
layout: topic
area: infrastructure
title: Infrastructure
---

How to run models faster and for less—spanning serving engines, low-level kernels, custom hardware, lab software stacks and compute economics. Separate pages cover [accelerator benchmarks](accelerator-benchmarks/), [agents writing kernels](agents-writing-kernels/) and [formal verification](../formal-verification/).

## Serving {#serving}

[Orca][orca-2022] introduced iteration-level scheduling (continuous batching), letting finished requests leave and new ones join at every decoding step instead of waiting for a whole batch. For every word it writes, a model uses results it has already computed. They are kept in the KV cache, which takes a lot of GPU memory. [vLLM][vllm-2023] manages it in pages, as an operating system does with memory, so almost nothing is wasted and throughput rises 2 to 4 times. [SGLang][sglang-2024] lets requests reuse the same cache, which suits programs that call a model again and again, such as [agents](../agents/). [DistServe][distserve-2024] puts reading the input and writing the output on different GPUs, so that they do not slow each other down. [Mooncake][mooncake-2024] builds Kimi's serving platform around a disaggregated KV-cache pool across cluster CPU, DRAM and SSD, raising real-workload request capacity by 75%. For sparse MoE models, [MegaScale-Infer][megascale-infer-2025] goes a step further by disaggregating attention and expert FFN modules onto separate pools and hiding communication with ping-pong micro-batching.

## Faster computation {#faster-computation}

[FlashAttention][flashattention-2022] moves less data between the slow and the fast memory of a GPU; the result of attention is the same, and GPT-2 trains 3 times faster. [FlashAttention-4][flashattention4-2026] redesigns the pipeline for Blackwell GPUs—where tensor-core throughput doubled faster than shared-memory bandwidth and exponential units—reaching up to 1,613 TFLOPs/s (71% utilisation, up to 1.3× over cuDNN 9.13 and 2.7× over Triton on B200 BF16), and is written in Python-embedded CuTe-DSL with 20–30× faster compilation than C++ templates. In [Speculative Decoding][speculative-decoding-2023], a small model guesses several words and the large one checks them in one go: the output is the same, 2 to 3 times faster. [AWQ][awq-2024] compresses the weights, after finding that protecting the most important 1% of them greatly reduces the error.

Serving engines split a model's forward pass into about a hundred small kernels, and the GPU idles between them. A [megakernel][megakernel-2025] merges the whole pass into one. For Llama-1B writing a single sequence on an H100, [vLLM and SGLang](#serving) use at most 50% of the memory bandwidth; the megakernel uses 78% and is over 1.5 times faster.

## Lab stacks {#lab-stacks}

The frontier labs have diverged on software and silicon.

- **SpaceX / xAI** originally trained Grok on a [custom stack of Kubernetes, Rust and JAX][xai-grok-2023], picking Rust for reliability with a small team. In December 2026, Elon Musk said the team had replaced JAX—which he claimed could not scale past about 45,000 GPUs—with a custom C/C++ stack targeting 220,000 NVIDIA GB300s (estimating about 20 days rather than over six months for a 3.6T model), describing the style as ["not object oriented, just C"][musk-just-c-2026] and noting ["some Rust here and there"][musk-c-stack-2026] (its open-source coding harness [grok-build][grok-build-2026] is in Rust). In the same thread, SpaceXSI engineer Joe Doliner argued that [coding agents](../agents/coding-agents/) have flipped the old Python trade-off: code is now cheap enough that C++ with an agent is more flexible than Python without paying Python's performance cost.
- **Anthropic** trains and serves Claude natively across [four chip families][anthropic-prospectus-2026]—AWS Trainium, Google TPUs, NVIDIA GPUs and AMD GPUs—managed as a single fungible pool. It names AWS its primary training partner with [over one million Trainium2 chips in use][anthropic-amazon-compute-2026] and up to 5 GW of added AWS capacity, alongside a [multi-gigawatt Google and Broadcom TPU deal][anthropic-google-broadcom-2026] starting in 2027. On the serving side, as API traffic grew roughly 1,800 times from early 2024 to fall 2026, it [migrated its Messages API from Python to Rust][anthropic-rust-api-2026]: an incremental rewrite cut CPU by only 8% to 10%, whereas the full rewrite cut CPU per request by about 70% and median time to first token by about 20%. Claude wrote the initial request path in about a week, but verifying parity against live traffic took months.
- **OpenAI** [standardised on PyTorch][openai-pytorch-2020] for research speed and built [Triton][openai-triton-2021] so researchers can write fast GPU kernels without CUDA. Its developer tooling has leaned toward Rust, including [Codex CLI][codex-cli-2026] and the [acquisition of Astral][openai-astral-2026] (the team behind uv, Ruff and ty).

## Why the same question gets different answers {#nondeterminism}

Even with randomness turned off, the same question can get different answers. [Thinking Machines][tml-nondeterminism-2025] found the main reason: the number of requests a [server](#serving) handles together varies, and the computed numbers differ slightly with it. Make the computation independent of that number, and the answer is the same every time.

[Vosti][vosti-2026], an inference engine for one GPU, comes with a [proof](../formal-verification/) of this. The proof says that the answers agree, not that they are right. The guarantee can cost speed: in an agent-like workload, Vosti is slower than the default modes of vLLM and SGLang.

## FPGA {#fpga}

[FlightLLM][flightllm-2024] runs large models on an FPGA, with 6 times the energy efficiency of a V100S GPU when handling one request at a time. [ScaleHLS][scalehls-2022] is a tool for hardware design that automatically optimises designs written in C or C++.

## Spending on compute {#compute-spending}

At Anthropic, compute is the largest expense, and research takes more of the money than serving customers. In the first nine months of 2026, it [had revenue][anthropic-prospectus-2026] of $33.2 billion and spent $18.8 billion on compute and infrastructure. Cost of revenue, nearly all of it compute for customers, was $4.8 billion; research and development, including staff and [Claude's use inside the company](../agents/working-with-agents/), was $19.2 billion.

Revenue has outgrown the compute bill: by [its own figures][anthropic-ipo-factsheet-2026], each dollar of compute brought in $0.40 in early 2025 and $1.72 in the third quarter of 2026, though that was down from $2.08 the quarter before.

A [Shixiang Tech roundtable][shixiang-2026-roundtable] still thinks the business is weak. Customers switch to whichever model is strongest, and a model stays competitive for about six months, so the economics look more like manufacturing than software.

{% include refs.md %}
