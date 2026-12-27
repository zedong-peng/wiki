---
layout: concept
areas: [infrastructure]
title: Serving
---

For every word it writes, a model uses results it has already computed. They are kept in the KV cache, which takes a lot of GPU memory. [vLLM][vllm-2023] manages it in pages, as an operating system does with memory, so almost nothing is wasted and throughput rises 2 to 4 times. [SGLang][sglang-2024] lets requests reuse the same cache, which suits programs that call a model again and again, such as [agents](../../agents/). [DistServe][distserve-2024] puts reading the input and writing the output on different GPUs, so that they do not slow each other down.

{% include refs.md %}
