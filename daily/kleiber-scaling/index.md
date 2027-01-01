---
layout: daily-article
title: Kleiber's metabolic scaling
math: true
---

An elephant is not a scaled-up mouse. [Kleiber (1932)](https://doi.org/10.3733/hilg.v06n11p315) compiled metabolic measurements across mammals and found that basal metabolic rate $B$ scales with body mass $M$ to the power 3/4:

$$
B \propto M^{3/4}
$$

A 100-fold increase in mass yields only a $100^{3/4} \approx 31.6$-fold increase in metabolism, not the $100^{2/3} \approx 21.5$ predicted by Rubner's 19th-century surface law (heat loss limited by surface area). A common approximation puts basal metabolism at about $70 w^{3/4}$ kcal/day or $3.4 w^{3/4}$ watts ([Smil, 2000](https://doi.org/10.1038/35001159)).

Per-kilogram metabolic rate falls as $B/M \propto M^{-1/4}$: larger animals are more efficient per unit mass.

## Transport-network explanations {#transport}

[West, Brown, and Enquist (1997)](https://doi.org/10.1126/science.276.5309.122) proposed that the 3/4 exponent emerges from constraints on biological transport networks. They assumed:

1. Networks are space-filling fractals distributing resources to all cells.
2. Terminal units (capillaries) are invariant across species.
3. Transport energy is minimized.

Under these assumptions, the number of terminal units—and hence total metabolism—scales as $M^{3/4}$. [Banavar, Maritan, and Rinaldo (1999)](https://www.nature.com/articles/20144) derived the same result with fewer geometric assumptions, using network flow optimization.

## Debate over the exponent {#debate}

The exact value remains contested. [Dodds, Rothman, and Weitz (2001)](https://doi.org/10.1006/jtbi.2000.2238) ([arXiv](https://arxiv.org/abs/physics/0007096)) argued that the data do not clearly reject the classical 2/3 surface-law prediction. [Kolokotrones et al. (2010)](https://doi.org/10.1038/nature08920) found that log–log plots show slight curvature, with local exponents varying between 2/3 and 3/4 depending on body size.

## Rent's rule in chips {#rent}

A structurally similar scaling law appears in integrated circuits. [Landman and Russo (1971)](https://doi.org/10.1109/T-C.1971.223159) observed that the number of external pins $T$ of a logic block scales with the number of internal gates $g$ as:

$$
T = t \cdot g^p
$$

The Rent exponent $p$ typically falls between 0.5 and 0.8. Though the mechanism differs from biological metabolism, the pattern is the same: as a system grows, its boundary resources (pins, capillaries) grow more slowly than its interior, so each internal unit receives a smaller share of external access.
