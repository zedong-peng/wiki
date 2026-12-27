---
layout: concept
areas: [quant]
title: 过拟合
---

发表过的[因子](../factors/)有几百个，试了这么多，总有一些是碰巧好看。[Harvey、Liu 和 Zhu][harvey-liu-zhu-2016] 认为新因子的 t 值要超过 3.0，而不是通常的 2.0，还说金融经济学里大多数声称的发现很可能是假的。[Jensen、Kelly 和 Pedersen][jkp-2023] 不同意：他们研究的 153 个因子大多能复现，可以归成 13 个主题，在覆盖 93 个国家的数据上样本外也有效。

一个人回测很多策略，也会遇到同样的问题。[Deflated Sharpe ratio][deflated-sharpe-2014] 按试过多少个策略、收益是否服从正态分布，修正策略的夏普比率。

{% include refs.md %}
