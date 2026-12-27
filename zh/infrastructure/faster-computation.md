---
layout: concept
areas: [infrastructure]
title: 加速计算
---

[FlashAttention][flashattention-2022] 少在 GPU 的慢内存和快内存之间搬数据，注意力的结果不变，训练 GPT-2 快了 3 倍。[Speculative Decoding][speculative-decoding-2023] 让小模型先猜几个词，大模型一次检查完，输出不变，快 2 到 3 倍。[AWQ][awq-2024] 压缩权重：它发现只要保护好最重要的 1%，误差就会小很多。

推理引擎把模型的一次前向计算拆成约一百个小 kernel，GPU 在 kernel 之间会空等。[Megakernel][megakernel-2025] 把整次前向合成一个 kernel。在 H100 上让 Llama-1B 生成单条序列时，[vLLM 和 SGLang](../serving/) 最多只用到 50% 的显存带宽，megakernel 用到 78%，快 1.5 倍以上。

{% include refs.md %}
