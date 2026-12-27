---
layout: concept
areas: [pretrain]
title: 规模
---

[Scaling Laws][scaling-laws-2020] 发现，模型越大、数据越多、算力越多，预测误差就越低，而且降得很有规律；网络的宽度和深度影响很小。所以给定一笔算力，可以算出模型该多大、数据该多少。

[DeepSeek-V3][deepseek-v3-2024] 是公开了训练细节的大模型：一共 6710 亿参数，每个词只用其中 370 亿；读了 14.8 万亿 token，整个训练用了约 279 万 H800 GPU 小时。

{% include refs.md %}
