---
layout: concept
areas: [infrastructure]
title: 为什么同一个问题答案会变
---

把随机性关掉，同一个问题还是会得到不同的回答。[Thinking Machines][tml-nondeterminism-2025] 找到的主要原因是，[服务器](../serving/)每次一起处理的请求数量不一样，算出来的数会有细小差别。让计算不受这个数量影响，回答就能每次都一样。

杜克大学的 [Vosti][vosti-2026] 是一个单 GPU 推理引擎，并且[证明](../../formal-verification/)了这一点：模型和部署固定时，不管请求怎么拼批、怎么缓存，同样的提示词得到的结果每一位都相同。它证明的是答案一致，不是答案正确。它写输出的速度是 vLLM batch-invariant 模式的 1.36 到 3.19 倍，但读提示词更慢；在模拟 agent 的负载上，它比 vLLM 和 SGLang 的默认模式慢，也比 SGLang 自己的确定性模式慢。

{% include refs.md %}
