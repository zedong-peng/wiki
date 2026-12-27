---
layout: concept
areas: [quant]
title: Portfolios
---

[Markowitz][markowitz-1952] chooses a portfolio by its expected return and variance: the highest return for a given risk. But both are estimated with error. [DeMiguel, Garlappi and Uppal][demiguel-2009] tested 14 such models on seven datasets, and none was consistently better than splitting the money equally (1/N). With 25 assets, the mean-variance model would need about 3,000 months of data to win.

[Ledoit and Wolf][ledoit-wolf-2004] argue that nobody should use the sample covariance matrix to optimise a portfolio. Shrinking it pulls the most extreme values toward the centre; on real stock data this lowers tracking error against a benchmark.

{% include refs.md %}
