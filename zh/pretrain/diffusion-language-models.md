---
layout: concept
areas: [pretrain]
title: 扩散语言模型
---

普通语言模型从左到右，一次写一个词。扩散语言模型先把词遮住，再一步步填回来，所以能同时写好几个。

[MDLM][mdlm-2024] 说明简单的遮词训练就能做得不错，接近普通模型。[LLaDA][llada-2025] 从头训了一个 80 亿参数的，上下文学习能和 LLaMA3 8B 相比。[BD3-LM][block-diffusion-2025] 把文字分成块，块之间从左到右，块里面用扩散，这样想写多长就写多长，也能用上 [KV 缓存](../../infrastructure/serving/)。

实际速度曾经是短板。[Fast-dLLM][fast-dllm-2025] 不用重新训练，给它补上 KV 缓存，并且只同时写那些有把握的词，吞吐最高提升 27.6 倍。

{% include refs.md %}
