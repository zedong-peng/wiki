---
layout: topic
area: quant
title: Quant
---

Quant investing follows rules tested on data: find signals that predict returns, check that they are not luck, combine them into a portfolio, and trade without losing the gain to costs.

## Factors {#factors}

[Fama and French][fama-french-1993] explained average stock returns with three factors: the market as a whole, the size of the firm, and its book-to-market ratio (value). [Jegadeesh and Titman][momentum-1993] found momentum: buying the stocks that did best over the past few months and selling those that did worst earns money over the next 3 to 12 months. [Time series momentum][tsmom-2012] looks at each asset on its own. In each of the 58 liquid futures studied, on stock indices, currencies, commodities and bonds, returns carry on for 1 to 12 months and partly reverse later.

## Overfitting {#overfitting}

Hundreds of [factors](#factors) have been published, and with that many tried, some will look good by chance. [Harvey, Liu and Zhu][harvey-liu-zhu-2016] say a new factor should clear a t-statistic of 3.0, not the usual 2.0, and that most claimed findings in financial economics are likely false. [Jensen, Kelly and Pedersen][jkp-2023] disagree: most of the 153 factors they study can be replicated, fall into 13 themes, and work out of sample in data from 93 countries.

The same problem hits a single researcher who backtests many strategies. The [deflated Sharpe ratio][deflated-sharpe-2014] corrects a strategy's Sharpe ratio for how many strategies were tried and for returns that are not normally distributed.

## Machine learning {#machine-learning}

[Gu, Kelly and Xiu][gkx-2020] compared machine learning methods for predicting stock returns. Trees and neural networks did best, because they capture interactions between predictors that linear models miss, and in some cases they doubled the performance of the best regression-based strategies. All the methods agree on the strongest signals: variations on [momentum](#factors), liquidity and volatility. [Qlib][qlib-2020] is Microsoft's open platform for this work, from data to backtest.

[Lopez-Lira and Tang][chatgpt-stocks-2023] asked GPT-4 whether news headlines published after its knowledge cutoff were good or bad for a company. Its scores predict the drift that follows, especially for small stocks and bad news. The ability grows with model size, and the strategy earns less as more investors use language models.

## Portfolios {#portfolios}

[Markowitz][markowitz-1952] chooses a portfolio by its expected return and variance: the highest return for a given risk. But both are estimated with error. [DeMiguel, Garlappi and Uppal][demiguel-2009] tested 14 such models on seven datasets, and none was consistently better than splitting the money equally (1/N). With 25 assets, the mean-variance model would need about 3,000 months of data to win.

[Ledoit and Wolf][ledoit-wolf-2004] argue that nobody should use the sample covariance matrix to optimise a portfolio. Shrinking it pulls the most extreme values toward the centre; on real stock data this lowers tracking error against a benchmark.

## Market microstructure {#market-microstructure}

[Kyle][kyle-1985] modelled a market with one informed trader, noise traders and market makers. The informed trader hides among the noise and trades gradually, so prices take in the private information a little at a time; by the end of trading, all of it. [Cont, Kukanov and Stoikov][ofi-2014] found in 50 US stocks that over short intervals, prices move mainly with order flow imbalance, the gap between buying and selling pressure at the best bid and ask. The relation is linear, with a slope inversely proportional to the depth of the market.

[Almgren and Chriss][almgren-chriss-2001] work out how to split a large order. Trading fast moves the price against you; trading slowly leaves you exposed to price changes for longer. They give the efficient frontier between the two.

## Forecasting {#forecasting}

Forecasting events rather than prices. [Halawi and colleagues][halawi-2024] built a system that searches for news, has a language model forecast, and combines the answers. On questions from forecasting platforms asked after the models' knowledge cutoff, it came close to the crowd of competitive forecasters, and in some settings beat it.

[ForecastBench][forecastbench-2025] keeps asking 1,000 questions whose answers are not yet known, so no model can have seen them. In 2024 expert forecasters beat the best model. By [July 2026][forecastbench-parity-2026], several AI systems were statistically indistinguishable from superforecasters, and one ranked above the superforecasters' median on questions from prediction markets, though the superforecasters' own forecasts date from 2024.

## Trading agents {#trading-agents}

[NanoQuant][nanoquant-2026] tests language models in a simulated order-book exchange where ten bots trade against noisy customers and each other. After 30 models iterate alone in an arena and a swarm of up to seven agents shares code and scores across 22 seasons (403 bots), the best bot ties a professional human quant trader over 1,000 days (+17.9% vs. +17.6% certainty-equivalent growth).

{% include refs.md %}
