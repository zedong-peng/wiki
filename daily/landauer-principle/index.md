---
layout: daily-article
title: Landauer's principle
math: true
---

Computation does not inherently require energy; erasure does. Rolf Landauer showed in 1961 that any logically irreversible operation—one that compresses multiple input states into a single output—must dissipate a minimum amount of heat. This connects information theory to thermodynamics and resolves the century-old Maxwell's demon paradox.

## Irreversibility and heat {#irreversibility}

[Landauer (1961)](https://dl.acm.org/doi/10.1147/rd.53.0183) divided logic gates into two classes:

- **Reversible (one-to-one)**: the output uniquely determines the input. Examples include NOT and the three-input Toffoli gate.
- **Irreversible (many-to-one)**: multiple inputs map to the same output. Examples include RESET to zero, AND, and OR.

RESET to zero compresses phase-space volume. If a bit is equally likely to be 0 or 1, resetting it reduces information entropy by $\Delta S_{\text{info}} = k_B \ln 2$. By Liouville's theorem, microscopic physics is reversible—phase-space volume is conserved—so this entropy must be expelled to the environment. At temperature $T$, the minimum heat dissipated is:

$$
Q_{\min} = k_B T \ln 2
$$

At room temperature (300 K), this is about $2.87 \times 10^{-21}$ J per bit erased. If the bit was already in a known state (entropy zero), erasing it requires no energy—the tax is on destroyed uncertainty, not on the operation count.

## Maxwell's demon resolved {#maxwell}

Maxwell's demon appears to violate the second law: a being who sorts fast and slow molecules could create a temperature gradient without doing work. Leó Szilard (1929) suggested the demon pays when measuring the molecule's state. [Bennett (1973)](https://dl.acm.org/doi/10.1147/rd.176.0525) and [Bennett (1982)](https://doi.org/10.1007/BF02084158) showed this is wrong.

Bennett proved that any Turing machine can be made logically reversible by keeping a history of intermediate states. Measurement itself, starting from a known blank state, can be reversible in the quasi-static limit. The demon's thermodynamic bill comes when it erases its memory to start the next cycle. A blank storage medium is low-entropy fuel; writing to it can extract work, but closing the loop by erasing restores the debt.

## Experimental verification {#experiment}

[Bérut et al. (2012)](https://www.nature.com/articles/nature10872) directly verified Landauer's bound using a colloidal particle in a double-well optical trap representing one bit. When erasure was slow (quasi-static), average dissipated heat converged to $k_B T \ln 2$. Faster erasure produced more heat.

## Silicon chips and the seven-order gap {#silicon}

[Horowitz (2014)](https://ieeexplore.ieee.org/document/6757323) gave benchmark energy costs for 45 nm CMOS:

| Operation | Energy |
|-----------|--------|
| 8-bit integer add | 0.03 pJ |
| 8-bit integer multiply | 0.2 pJ |
| 64-bit cache read (8 KB) | 10 pJ |
| DRAM read | 1.3–2.6 nJ |

An 8-bit add at 0.03 pJ is about $10^7$ times the Landauer limit; a DRAM read exceeds it by more than $10^{11}$. Three walls stand between silicon and the thermodynamic floor:

1. **Signal-to-noise**: CMOS must resist $k_B T$ thermal noise at GHz frequencies, requiring large charge swings and dissipating $\frac{1}{2}CV^2$ per transition.
2. **Logical vs. physical reversibility**: Reversible neural network architectures (e.g., RevNet) save activation memory, not thermodynamic energy—the transistors still switch.
3. **Data movement**: A DRAM read costs about 60,000 times an 8-bit add. Locality and on-chip reuse dominate energy budgets.
