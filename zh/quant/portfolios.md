---
layout: concept
areas: [quant]
title: 投资组合
---

[Markowitz][markowitz-1952] 按预期收益和方差挑投资组合：同样的风险下收益最高。但这两样都是估出来的，有误差。[DeMiguel、Garlappi 和 Uppal][demiguel-2009] 在七个数据集上试了 14 个这类模型，没有一个能稳定胜过把钱平均分（1/N）。25 个资产时，均值方差模型大约要 3000 个月的数据才能赢。

[Ledoit 和 Wolf][ledoit-wolf-2004] 认为谁都不该拿样本协方差矩阵去优化投资组合。把它收缩一下，最极端的数会被拉向中间；在真实股票数据上，相对基准的跟踪误差变小了。

{% include refs.md %}
