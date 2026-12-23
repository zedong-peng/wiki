---
layout: topic
area: linear-attention
title: 线性注意力
description: 每个 token 的开销不随长度增长的序列模型。
---

普通注意力每一步都要回看前面所有 token，文本越长，计算和缓存就越大。这里的模型把过去压缩进一个固定大小的状态。这样可能丢掉一些细节，这也是有些模型仍保留几层普通注意力的原因之一。
