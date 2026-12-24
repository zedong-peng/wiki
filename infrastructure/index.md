---
layout: topic
area: infrastructure
title: Infrastructure
---

How to run models faster and for less.

## Serving

For every word it writes, a model uses results it has already computed. They are kept in the KV cache, which takes a lot of GPU memory. [vLLM][vllm-2023] manages it in pages, as an operating system does with memory, so almost nothing is wasted and throughput rises 2 to 4 times. [SGLang][sglang-2024] lets requests reuse the same cache, which suits programs that call a model again and again, such as agents. [DistServe][distserve-2024] puts reading the input and writing the output on different GPUs, so that they do not slow each other down.

## Faster computation

[FlashAttention][flashattention-2022] moves less data between the slow and the fast memory of a GPU; the result of attention is the same, and GPT-2 trains 3 times faster. In [Speculative Decoding][speculative-decoding-2023], a small model guesses several words and the large one checks them in one go: the output is the same, 2 to 3 times faster. [AWQ][awq-2024] compresses the weights, after finding that protecting the most important 1% of them greatly reduces the error.

## Why the same question gets different answers

Even with randomness turned off, the same question can get different answers. [Thinking Machines][tml-nondeterminism-2025] found the main reason: the number of requests a server handles together varies, and the computed numbers differ slightly with it. Make the computation independent of that number, and the answer is the same every time.

## FPGA

[FlightLLM][flightllm-2024] runs large models on an FPGA, with 6 times the energy efficiency of a V100S GPU when handling one request at a time. [ScaleHLS][scalehls-2022] is a tool for hardware design that automatically optimises designs written in C or C++.

## Spending on compute

[Anthropic's prospectus][anthropic-prospectus-2026] for its November 2026 IPO shows what compute costs at a frontier lab. In the first nine months of 2026, revenue was $33.2 billion, and compute and infrastructure, at $18.8 billion, was the largest expense. Serving customers is the smaller part. Cost of revenue, nearly all of it compute for customer workloads, was $4.8 billion. Research and development, which covers the compute for training, research and Claude's use inside the company as well as staff, was $19.2 billion. In the third quarter, revenue grew 1,127% from a year earlier and compute spending 382%. The models run on four kinds of chips: AWS Trainium, Google TPUs, NVIDIA GPUs and AMD GPUs.

{% include refs.md %}
