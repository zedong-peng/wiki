---
layout: concept
areas: [quant]
title: Machine learning
---

[Gu, Kelly and Xiu][gkx-2020] compared machine learning methods for predicting stock returns. Trees and neural networks did best, because they capture interactions between predictors that linear models miss, and in some cases they doubled the performance of the best regression-based strategies. All the methods agree on the strongest signals: variations on [momentum](../factors/), liquidity and volatility. [Qlib][qlib-2020] is Microsoft's open platform for this work, from data to backtest.

[Lopez-Lira and Tang][chatgpt-stocks-2023] asked GPT-4 whether news headlines published after its knowledge cutoff were good or bad for a company. Its scores predict the drift that follows, especially for small stocks and bad news. The ability grows with model size, and the strategy earns less as more investors use language models.

{% include refs.md %}
