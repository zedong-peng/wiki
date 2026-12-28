---
layout: concept
areas: [infrastructure]
title: 为什么同一个问题答案会变
---

把随机性关掉，同一个问题还是会得到不同的回答。[Thinking Machines][tml-nondeterminism-2025] 找到的主要原因是，[服务器](../serving/)每次一起处理的请求数量不一样，算出来的数会有细小差别。让计算不受这个数量影响，回答就能每次都一样。

单 GPU 推理引擎 [Vosti][vosti-2026] [证明](../../formal-verification/)了自己能做到这一点。它证明的是答案一致，不是答案正确。这个保证可能要牺牲速度：在模拟 agent 的负载上，它比 vLLM 和 SGLang 的默认模式慢。

{% include refs.md %}
