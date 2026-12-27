---
layout: concept
areas: [infrastructure]
title: Faster computation
---

[FlashAttention][flashattention-2022] moves less data between the slow and the fast memory of a GPU; the result of attention is the same, and GPT-2 trains 3 times faster. In [Speculative Decoding][speculative-decoding-2023], a small model guesses several words and the large one checks them in one go: the output is the same, 2 to 3 times faster. [AWQ][awq-2024] compresses the weights, after finding that protecting the most important 1% of them greatly reduces the error.

Serving engines split a model's forward pass into about a hundred small kernels, and the GPU idles between them. A [megakernel][megakernel-2025] merges the whole pass into one. For Llama-1B writing a single sequence on an H100, [vLLM and SGLang](../serving/) use at most 50% of the memory bandwidth; the megakernel uses 78% and is over 1.5 times faster.

{% include refs.md %}
