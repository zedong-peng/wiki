---
layout: concept
areas: [quant]
title: Market microstructure
---

[Kyle][kyle-1985] modelled a market with one informed trader, noise traders and market makers. The informed trader hides among the noise and trades gradually, so prices take in the private information a little at a time; by the end of trading, all of it. [Cont, Kukanov and Stoikov][ofi-2014] found in 50 US stocks that over short intervals, prices move mainly with order flow imbalance, the gap between buying and selling pressure at the best bid and ask. The relation is linear, with a slope inversely proportional to the depth of the market.

[Almgren and Chriss][almgren-chriss-2001] work out how to split a large order. Trading fast moves the price against you; trading slowly leaves you exposed to price changes for longer. They give the efficient frontier between the two.

{% include refs.md %}
