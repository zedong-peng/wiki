---
layout: daily-article
title: Ergodicity and the Kelly criterion
math: true
---

A coin-flip game pays +50% on heads and −40% on tails. The single-round expected return is positive:

$$
\mathbb{E}\left[\frac{W_{t+1}}{W_t}\right] = 0.5 \times 1.5 + 0.5 \times 0.6 = 1.05
$$

After 100 rounds, expected wealth is $1.05^{100} \approx 131.5$ times the initial stake. Yet the most probable outcome—50 heads and 50 tails—leaves $(1.5 \times 0.6)^{50} = 0.9^{50} \approx 0.00515$ of the starting capital: a 99.5% loss. Played indefinitely, almost every path converges to zero.

## Ergodicity breaking {#ergodicity}

In additive processes, the ensemble average (across parallel worlds) equals the time average (one path over time). Multiplicative compounding breaks this equivalence. Extreme positive outcomes dominate the ensemble mean, but a single timeline almost never realizes them.

The relevant quantity for one path is the logarithmic growth rate:

$$
g = \mathbb{E}[\ln(W_{t+1}/W_t)] = \frac{1}{2}\ln(1.5) + \frac{1}{2}\ln(0.6) = \frac{1}{2}\ln(0.9) \approx -0.0527
$$

Each round shrinks wealth by about 5.13% in log terms. [Daniel Bernoulli (1738/1954)](https://www.econometricsociety.org/publications/econometrica/browse/1954/01/01/exposition-new-theory-measurement-risk) introduced logarithmic utility to explain risk aversion; [Peters (2019)](https://www.nature.com/articles/s41567-019-0732-0) showed that no utility function is needed—the logarithm is simply the transform that makes a multiplicative process ergodic.

## The Kelly criterion {#kelly}

If only a fraction $f$ of wealth is bet each round, the log growth rate becomes:

$$
g(f) = \frac{1}{2}\ln(1 + 0.5f) + \frac{1}{2}\ln(1 - 0.4f)
$$

Maximizing over $f$ yields the Kelly fraction $f^* = 0.25$. At this bet size, the geometric growth factor is about 1.00623 per round—slow but positive. At $2f^* = 0.50$, growth drops to zero; beyond that, it turns negative.

[Kelly (1956)](https://onlinelibrary.wiley.com/doi/10.1002/j.1538-7305.1956.tb03809.x) ([Internet Archive](https://archive.org/details/bstj35-4-917)) proved a remarkable connection: in a 1:1 odds binary bet, if a private channel reveals the outcome with probability $p > 0.5$, the optimal bet fraction is $f^* = 2p - 1$, and the maximum growth rate (in bits per round) equals the Shannon capacity of a binary symmetric channel:

$$
G_{\max} = 1 - H_2(p) = C
$$

The gambler's edge and the channel's information transmission are the same number.

## Volatility drag in continuous time {#continuous}

In continuous-time geometric Brownian motion with drift $\mu$ and volatility $\sigma$, [Thorp (2006)](https://gwern.net/doc/statistics/decision/2006-thorp.pdf) showed that log growth is:

$$
g(f) = f\mu - \frac{1}{2}f^2\sigma^2
$$

Return scales linearly with leverage; volatility drag scales quadratically. Half-Kelly ($\frac{1}{2}f^*$) retains 3/4 of maximum growth while cutting variance to 1/4—a common choice when parameter estimates are uncertain.

The same structure appears in leveraged ETFs (volatility decay erodes returns) and in deep learning (the product of Jacobian matrices along a network has variance that compounds across layers; learning rates must be small enough that the variance term does not dominate).
