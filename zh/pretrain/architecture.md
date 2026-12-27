---
layout: concept
areas: [pretrain]
title: 模型结构
---

Transformer 的注意力让每个词都看前面所有的词，文本越长越慢。一类改法是把读过的内容压进一个状态里。[Mamba][mamba-2023] 根据当前的词决定记什么、忘什么，计算量只随长度线性增长，30 亿参数的版本能追上两倍大的 Transformer。[Gated DeltaNet][gated-deltanet-2025] 把两种改状态的办法合在一起，一种负责快速清空，一种负责只改一处，多项测试超过 Mamba2。

[mHC][mhc-2025] 改的是残差连接。把它加宽、多连几条能提升效果，但训练会不稳，也难做大；mHC 给这些连接加了约束，解决了这个问题。

{% include refs.md %}
