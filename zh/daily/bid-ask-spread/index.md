---
layout: daily-article
title: 买卖价差
math: true
---

做市商同时报出买价和卖价，但愿意成交的人并不是随机的。掌握私有信息的人只在价格对自己有利时才交易，因此每一笔成交本身就是关于资产价值的负面信号。买卖价差正是对这种逆向选择的补偿，即使做市商没有库存成本、处于完全竞争中也必须存在。

## 逆向选择与 Glosten–Milgrom 模型 {#glosten-milgrom}

[Glosten 和 Milgrom (1985)](https://www.sciencedirect.com/science/article/pii/0304405X85900443) 证明：只要有一部分交易者更懂内情，价差就必然存在。假设资产真实价值 $V$ 以相等概率为 100 或 0。比例为 $\alpha$ 的交易者是知情者，知道 $V$ 并只在有利时交易；其余人出于流动性需求，无论 $V$ 如何都等概率买入或卖出。

如果做市商把买卖价都定在先验均值 50，每笔和知情者的交易都亏 50。为了不亏不赚，做市商必须在观察到交易方向后更新信念。卖价（ask）变成在买单条件下的期望：

$$
A = \mathbb{E}[V \mid \text{Buy}] = 50(1 + \alpha)
$$

买价（bid）是在卖单条件下的期望：

$$
B = \mathbb{E}[V \mid \text{Sell}] = 50(1 - \alpha)
$$

价差 $S = A - B = 100\alpha$ 不是利润，而是非知情者补贴知情者的转移支付。以 $\alpha = 0.2$ 为例，做市商报买价 40、卖价 60。碰到知情者（概率 0.2），每笔亏 40；碰到噪声交易者（概率 0.8），每笔赚 10。期望利润为零。

## 噪声即掩护：Kyle 模型 {#kyle}

[Kyle (1985)](https://www.econometricsociety.org/publications/econometrica/browse/1985/11/01/continuous-auctions-and-insider-trading) 把分析扩展到连续拍卖。知情者逐步下单以隐藏信息，噪声交易提供掩护。市场噪声越大，深度越深，知情者就能更久地利用信息优势获利。市场深度随噪声交易量增长。

## 速度作为私有信息 {#speed}

现代高频交易在没有内幕消息的情况下制造出逆向选择。[Budish、Cramton 和 Shim (2015)](https://ericbudish.org/publication/the-high-frequency-trading-arms-race-frequent-batch-auctions-as-a-market-design-response/) 指出，采用串行处理的连续限价订单簿会把公开信息变成一场竞速。当公共价格信号到达时，做市商必须在套利者吃掉旧报价之前撤单。最快的套利者赢，其余人一无所获。

对做市商而言，旧报价被狙击造成的损失在数学上与被知情交易者收割一模一样。他们只能拉宽价差，让所有参与者分摊被最快者抽走的税。作者提出频繁批量拍卖——按固定间隔离散出清——以消除速度优势、压缩价差。
