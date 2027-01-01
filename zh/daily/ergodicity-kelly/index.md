---
layout: daily-article
title: 遍历性与凯利判据
math: true
---

一个硬币游戏：正面财富变 1.5 倍（+50%），反面变 0.6 倍（−40%）。单轮期望收益为正：

$$
\mathbb{E}\left[\frac{W_{t+1}}{W_t}\right] = 0.5 \times 1.5 + 0.5 \times 0.6 = 1.05
$$

玩 100 轮，期望财富是初始的 $1.05^{100} \approx 131.5$ 倍。然而最典型结果——50 次正面、50 次反面——只剩 $(1.5 \times 0.6)^{50} = 0.9^{50} \approx 0.00515$，亏掉 99.5%。无限玩下去，几乎每条路径都趋近于零。

## 遍历性破缺 {#ergodicity}

加性过程中，系综平均（平行世界的均值）等于时间平均（单条路径的长期均值）。乘性复利打破了这一等价。极端正面结果主导系综均值，但单条时间线几乎不可能实现它们。

对单条路径而言，关键量是对数增长率：

$$
g = \mathbb{E}[\ln(W_{t+1}/W_t)] = \frac{1}{2}\ln(1.5) + \frac{1}{2}\ln(0.6) = \frac{1}{2}\ln(0.9) \approx -0.0527
$$

每轮财富在对数意义上缩水约 5.13%。[Daniel Bernoulli (1738/1954)](https://www.econometricsociety.org/publications/econometrica/browse/1954/01/01/exposition-new-theory-measurement-risk) 引入对数效用来解释风险厌恶；[Peters (2019)](https://www.nature.com/articles/s41567-019-0732-0) 指出不需要效用函数——对数只是把乘性过程变回可遍历的数学变换。

## 凯利判据 {#kelly}

如果每轮只押财富的一部分 $f$，对数增长率变为：

$$
g(f) = \frac{1}{2}\ln(1 + 0.5f) + \frac{1}{2}\ln(1 - 0.4f)
$$

对 $f$ 求最大得凯利比例 $f^* = 0.25$。在此仓位下，几何增长因子约为每轮 1.00623——慢但为正。押到 $2f^* = 0.50$ 时增长归零；超过则转负。

[Kelly (1956)](https://onlinelibrary.wiley.com/doi/10.1002/j.1538-7305.1956.tb03809.x)（[Internet Archive](https://archive.org/details/bstj35-4-917)）证明了一个惊人联系：在 1:1 赔率的二元赌局中，如果私密信道以概率 $p > 0.5$ 传回结果，最优仓位是 $f^* = 2p - 1$，最大增长率（比特/轮）恰好等于二进制对称信道的香农容量：

$$
G_{\max} = 1 - H_2(p) = C
$$

赌徒的优势与信道的信息传输量是同一个数。

## 连续时间的方差税 {#continuous}

在连续时间几何布朗运动中，设漂移为 $\mu$、波动率为 $\sigma$，[Thorp (2006)](https://gwern.net/doc/statistics/decision/2006-thorp.pdf) 给出对数增长为：

$$
g(f) = f\mu - \frac{1}{2}f^2\sigma^2
$$

收益随杠杆线性增长，方差税随杠杆平方增长。半凯利（$\frac{1}{2}f^*$）保留最大增长的 3/4、方差降为 1/4——参数估计不确定时的常见选择。

同样的结构出现在杠杆 ETF（波动损耗侵蚀收益）和深度学习中（网络沿层连乘的雅可比矩阵方差逐层累积，学习率必须小到方差项不主导）。
