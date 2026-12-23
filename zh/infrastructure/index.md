---
layout: topic
area: infrastructure
title: 基础设施
---

这一页讲怎么让模型跑得更快、更省。

## 推理服务

模型每写一个词，都要用到前面算过的结果。这些结果存在 KV 缓存里，很占显存。[vLLM][vllm-2023] 像操作系统管内存那样分页管理它，几乎不浪费，吞吐提升 2 到 4 倍。[SGLang][sglang-2024] 让不同请求重复使用同一份缓存，适合 agent 这种反复调用模型的程序。[DistServe][distserve-2024] 把读输入和写输出分到不同的 GPU，免得互相拖慢。

## 加速计算

[FlashAttention][flashattention-2022] 少在 GPU 的慢内存和快内存之间搬数据，注意力的结果不变，训练 GPT-2 快了 3 倍。[Speculative Decoding][speculative-decoding-2023] 让小模型先猜几个词，大模型一次检查完，输出不变，快 2 到 3 倍。[AWQ][awq-2024] 压缩权重：它发现只要保护好最重要的 1%，误差就会小很多。

## 为什么同一个问题答案会变

把随机性关掉，同一个问题还是会得到不同的回答。[Thinking Machines][tml-nondeterminism-2025] 找到的主要原因是，服务器每次一起处理的请求数量不一样，算出来的数会有细小差别。让计算不受这个数量影响，回答就能每次都一样。

## FPGA

[FlightLLM][flightllm-2024] 把大模型放到 FPGA 上跑，每次处理一个请求时，能效是 V100S 显卡的 6 倍。[ScaleHLS][scalehls-2022] 是做硬件设计的工具，能自动优化用 C/C++ 写的设计。

{% include refs.md %}
