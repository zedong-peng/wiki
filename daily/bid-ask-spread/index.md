---
layout: daily-article
title: The bid–ask spread
math: true
---

A market maker who quotes both a bid and an ask price faces a fundamental problem: the traders who choose to hit those quotes are not random. Those with private information trade only when the price is wrong, so any fill signals bad news about the asset's value. The bid–ask spread compensates for this adverse selection, even when the market maker has zero inventory cost and operates in perfect competition.

## Adverse selection and the Glosten–Milgrom model {#glosten-milgrom}

[Glosten and Milgrom (1985)](https://www.sciencedirect.com/science/article/pii/0304405X85900443) proved that a spread must exist whenever some traders are better informed. Suppose an asset's true value $V$ is either 100 or 0 with equal probability. A fraction $\alpha$ of traders are informed—they know $V$ and trade only when profitable—while the rest trade for liquidity reasons, equally likely to buy or sell regardless of $V$.

If the market maker sets both bid and ask at the prior mean of 50, every trade with an informed trader loses 50. To break even, the market maker must update beliefs after observing the direction of trade. The ask price becomes the conditional expectation given a buy:

$$
A = \mathbb{E}[V \mid \text{Buy}] = 50(1 + \alpha)
$$

The bid price is the conditional expectation given a sell:

$$
B = \mathbb{E}[V \mid \text{Sell}] = 50(1 - \alpha)
$$

The spread $S = A - B = 100\alpha$ is not profit—it is a cross-subsidy from uninformed traders to informed ones. With $\alpha = 0.2$, the market maker posts bid 40 and ask 60. Against informed traders (probability 0.2), each trade loses 40; against noise traders (probability 0.8), each trade earns 10. Expected profit is zero.

## Noise as cover: the Kyle model {#kyle}

[Kyle (1985)](https://www.econometricsociety.org/publications/econometrica/browse/1985/11/01/continuous-auctions-and-insider-trading) extended this to continuous auctions. Informed traders submit orders gradually to hide their information, and noise trading provides cover. The more noise in the market, the deeper it is, and the longer informed traders can profit from their edge. Market depth scales with noise trading volume.

## Speed as private information {#speed}

Modern high-frequency trading creates adverse selection without insider knowledge. [Budish, Cramton, and Shim (2015)](https://ericbudish.org/publication/the-high-frequency-trading-arms-race-frequent-batch-auctions-as-a-market-design-response/) showed that continuous-time limit order books with serial processing turn public information into a race. When a common price signal arrives, market makers must cancel stale quotes before arbitrageurs take them. The fastest arbitrageur wins; the rest get nothing.

For market makers, stale-quote losses are mathematically identical to losses against informed traders. They respond by widening spreads, taxing all participants to cover losses to the fastest few. The authors propose frequent batch auctions—discrete-time clearing at fixed intervals—to eliminate the speed advantage and compress spreads.
