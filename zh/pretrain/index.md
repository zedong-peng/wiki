---
layout: topic
area: pretrain
title: 预训练
---

预训练是让模型读大量文字，学会预测下一个词。

## 规模 {#scale}

[Scaling Laws][scaling-laws-2020] 发现，模型越大、数据越多、算力越多，预测误差就越低，而且降得很有规律；网络的宽度和深度影响很小。所以给定一笔算力，可以算出模型该多大、数据该多少。

[DeepSeek-V3][deepseek-v3-2024] 是公开了训练细节的大模型：一共 6710 亿参数，每个词只用其中 370 亿；读了 14.8 万亿 token，整个训练用了约 279 万 H800 GPU 小时。

## 模型结构 {#architecture}

Transformer 的注意力让每个词都看前面所有的词，文本越长越慢。一类改法是把读过的内容压进一个状态里。[Mamba][mamba-2023] 根据当前的词决定记什么、忘什么，计算量只随长度线性增长，30 亿参数的版本能追上两倍大的 Transformer。[Gated DeltaNet][gated-deltanet-2025] 把两种改状态的办法合在一起，一种负责快速清空，一种负责只改一处，多项测试超过 Mamba2。

[mHC][mhc-2025] 改的是残差连接。把它加宽、多连几条能提升效果，但训练会不稳，也难做大；mHC 给这些连接加了约束，解决了这个问题。

DeepSeek 的 [Engram][engram-2026] 在 MoE 的条件计算之外补上一条条件记忆轴，用现代化的 $O(1)$ N-gram 查表模块做静态知识检索。按 MoE 与 Engram 之间的 U 型分配规律扩展到 27B 参数，它在同参数、同算力下不仅知识题超过 MoE 基线（MMLU +3.4），推理（BBH +5.0）和长上下文检索（Multi-Query NIAH 从 84.2 升到 97.0）提升更大；确定性寻址还让查表可以从主机内存预取。

## 扩散语言模型 {#diffusion-language-models}

普通语言模型从左到右，一次写一个词。扩散语言模型先把词遮住，再一步步填回来，所以能同时写好几个。

[MDLM][mdlm-2024] 说明简单的遮词训练就能做得不错，接近普通模型。[LLaDA][llada-2025] 从头训了一个 80 亿参数的，上下文学习能和 LLaMA3 8B 相比。[BD3-LM][block-diffusion-2025] 把文字分成块，块之间从左到右，块里面用扩散，这样想写多长就写多长，也能用上 [KV 缓存](../infrastructure/#serving)。

实际速度曾经是短板。[Fast-dLLM][fast-dllm-2025] 不用重新训练，给它补上 KV 缓存，并且只同时写那些有把握的词，吞吐最高提升 27.6 倍。

## 智能体预训练 {#agentic-pretraining}

[SWE-PreTrain][swe-pretrain-2026] 不经过通用预训练，也不用教师模型，只在 32K 上下文下用[编程 agent](../agents/coding-agents/) 轨迹从零训练小模型。在 SWE-bench Verified 的 91 题子集上，22.8M 非词表参数模型解出 3 题，905M 解出 34 题；在线 RL 把 341M 的 pass@1 从 29.5% 提到 46.0%，主要靠教会它把活干完并留下补丁。

{% include refs.md %}
