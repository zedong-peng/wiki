---
layout: concept
areas: [infrastructure]
title: 推理服务
---

模型每写一个词，都要用到前面算过的结果。这些结果存在 KV 缓存里，很占显存。[vLLM][vllm-2023] 像操作系统管内存那样分页管理它，几乎不浪费，吞吐提升 2 到 4 倍。[SGLang][sglang-2024] 让不同请求重复使用同一份缓存，适合 [agent](../../agents/) 这种反复调用模型的程序。[DistServe][distserve-2024] 把读输入和写输出分到不同的 GPU，免得互相拖慢。

{% include refs.md %}
