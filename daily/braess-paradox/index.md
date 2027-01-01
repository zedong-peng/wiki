---
layout: daily-article
title: Braess's paradox
math: true
---

Adding capacity to a network can make everyone worse off. [Braess (1968)](https://link.springer.com/article/10.1007/BF01918335) proved that in road networks with selfish routing, opening a new zero-cost, infinite-capacity shortcut can increase every driver's travel time. The same phenomenon appears in mechanical linkages, electrical circuits, and data-center networks.

## The minimal example {#example}

Consider traffic from origin $S$ to destination $T$ through two intermediate nodes $A$ and $B$. Total flow is normalized to 1.

- **Upper route** $S \to A \to T$: the $S \to A$ leg has delay $c(x) = x$ (congestion-sensitive); the $A \to T$ leg has constant delay 1.
- **Lower route** $S \to B \to T$: the $S \to B$ leg has constant delay 1; the $B \to T$ leg has delay $c(x) = x$.

Without a shortcut, traffic splits evenly. Each route carries 0.5 flow with total delay $0.5 + 1 = 1.5$. This is both the Nash equilibrium and the social optimum.

Now add a zero-delay, unlimited-capacity link $A \to B$. Every driver prefers $S \to A \to B \to T$: the first leg's delay is lower until everyone takes it. At equilibrium, all traffic uses the new route, and each driver's delay is $1 + 0 + 1 = 2$—a 33% increase.

## Congestion externality {#externality}

The root cause is the gap between private and social cost. On edge $e$ with delay $c_e(x)$, total delay is $C_e(x) = x \cdot c_e(x)$. The marginal social cost of one more unit of flow is:

$$
C_e'(x) = c_e(x) + x \cdot c_e'(x)
$$

A selfish driver sees only the first term (the delay they experience), not the second (the delay they impose on everyone already on that edge).

## The price of anarchy {#poa}

[Roughgarden and Tardos (2002)](https://doi.org/10.1145/506147.506153) bounded the efficiency loss from selfish routing:

1. **4/3 bound for affine delays**: When every edge has delay $c_e(x) = a_e x + b_e$ with $a_e, b_e \ge 0$, the ratio of Nash-equilibrium total delay to optimal total delay (the price of anarchy) is at most 4/3 for any network topology.
2. **Bicriteria theorem**: For any continuous non-decreasing delay functions, selfish routing with demand $r$ achieves total delay no worse than the optimal routing with demand $2r$. For $M/M/1$ queueing delay $c_e(x) = 1/(u_e - x)$, doubling capacity makes selfish routing match the original optimum.

## Pigouvian tolls and network design {#tolls}

[Beckmann, McGuire, and Winsten (1955)](https://www.rand.org/pubs/research_memoranda/RM1488.html) showed that congestion pricing can restore efficiency. Setting a toll on each edge equal to the marginal externality at the social optimum, $\tau_e = x_e^* c_e'(x_e^*)$, makes selfish equilibrium coincide with the optimum.

[Cohen and Horowitz (1991)](https://www.nature.com/articles/352699a0) demonstrated analogous paradoxes in spring–rope mechanical systems and diode–resistor circuits: removing a component can improve performance. [Youn, Gastner, and Jeong (2008)](https://link.aps.org/doi/10.1103/PhysRevLett.101.128701) simulated real road networks in Boston, New York, and London, finding that selfish routing can increase total travel time by up to 30% over optimal, and that closing certain streets can reduce average delay.

In data-center networks, ECN (Explicit Congestion Notification) and backpressure signals play a role analogous to Pigouvian tolls, signaling congestion costs that individual flows would otherwise ignore.
