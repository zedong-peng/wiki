---
layout: daily-article
title: Kinetic proofreading
math: true
---

Isoleucine and valine differ by a single methylene group ($\text{-CH}_2-$). When both bind isoleucyl-tRNA synthetase, the binding free-energy difference $\Delta\Delta G$ is very small. From the Boltzmann distribution at thermodynamic equilibrium, the rate at which the enzyme mistakes valine for isoleucine is about:

$$
f_0 = e^{-\Delta\Delta G / k_B T} \approx 10^{-2}
$$

If protein synthesis really ran at a $1\%$ error rate, a 300-residue protein would be error-free with probability only $(0.99)^{300} \approx 4.9\%$. Measured error rates for tRNA aminoacylation and translation are about $10^{-4}$, and DNA replication is lower still, at $10^{-8}\text{–}10^{-10}$.

A classic 1976 experiment ([Hopfield et al., PNAS 1976](https://www.pnas.org/doi/10.1073/pnas.73.4.1164)) measured ATP consumption while isoleucyl-tRNA synthetase charged amino acids. Charging one correct isoleucine consumed 1.5 ATP on average, so about one-third of the correct intermediates were discarded midway; mischarging one valine consumed 270 ATP on average.

## The equilibrium limit {#equilibrium}

If the whole enzymatic reaction sits at thermodynamic equilibrium, with no external free-energy input, microscopic reversibility requires detailed balance no matter how complex the network or how many intermediates it has: around any closed loop, the product of the forward rate constants equals the product of the reverse rate constants.

The equilibrium concentration ratio between any intermediate and the initial free state therefore depends only on the free-energy difference $\Delta G$ between start and end, not on the path. At equilibrium the mismatch ratio of the correct substrate $R$ to the incorrect substrate $W$ is fixed at $f_0 = e^{-\Delta\Delta G / k_B T}$. Stacking several equilibrium filters without dissipation cannot lower this ratio. The cell's task is to use the same $\Delta\Delta G$ twice, independently, without altering the substrate.

## Dissipation breaks detailed balance {#mechanism}

[Hopfield (1974)](https://www.pnas.org/doi/10.1073/pnas.71.10.4135) proposed kinetic proofreading; [Ninio (1975)](https://www.sciencedirect.com/science/article/abs/pii/S0300908475801398) independently proposed a related mechanism the following year. The basic process has three steps:

1. **Binding recognition**: enzyme $E$ binds substrate to form $ER$ or $EW$. Because of the binding free-energy difference, the incorrect complex is present at a ratio $f_0$ relative to the correct complex.
2. **Irreversible activation**: ATP or GTP hydrolysis drives a nearly irreversible transition into the activated state $ER^{\ast}$ or $EW^{\ast}$. With the reverse flow cut off, the activated complex's later fate is set by the rates of the competing paths.
3. **Second discrimination**: the activated state can proceed to product (rate $v$) or dissociate and be discarded (correct-substrate off-rate $l_R$, incorrect-substrate off-rate $l_W$, with $l_R / l_W \approx f_0$).

For substrate $X \in \\{R, W\\}$, the probability that the activated state yields product is $\frac{v}{v + l_X}$. After the second filter the overall error rate is:

$$
f = f_0 \cdot \frac{v + l_R}{v + l_W}
$$

When the final reaction is slow ($v \ll l_R \ll l_W$), the second-stage discrimination factor approaches $\frac{l_R}{l_W} = f_0$, so:

$$
f_{\min} = f_0^2
$$

With $n$ irreversible proofreading stages in series, the theoretical floor falls to $f_0^{n+1}$.

To leave incorrect substrates enough time to dissociate, $l_R$ must be comparable to $v$ or larger, so even correct isoleucine is discarded about one-third of the time after ATP has been spent. The ATP costs for the two substrates stand in the ratio $1.5 / 270 = 1/180$, which lowers the $10^{-2}$ equilibrium error rate by about two further orders of magnitude, to $\sim 10^{-4}$.

## Speed, accuracy, and energy {#tradeoffs}

If $v$ is vanishingly small, the error rate approaches $f_0^2$, but throughput goes to zero; speeding $v$ up lets the error rate fall back toward $f_0$. [Murugan, Huse, and Leibler (2012)](https://www.pnas.org/doi/10.1073/pnas.1119911109) and [Banerjee, Kolomeisky, and Igoshin (2017)](https://www.pnas.org/doi/10.1073/pnas.1614838114) studied the trade-off among speed, accuracy, and energy cost: to keep enough synthetic throughput, the ribosome and DNA polymerase give up some of the highest attainable accuracy.

## Related mechanisms {#connections}

- **T-cell recognition**: a T-cell receptor (TCR) must pick out rare foreign antigens among many self peptides, and the equilibrium affinities sometimes differ by only a few-fold. [McKeithan (1995)](https://www.pnas.org/doi/10.1073/pnas.92.11.5042) argued that TCR signaling requires a sequence of phosphorylation steps, and that the process resets if the ligand falls off midway. Multi-stage kinetic proofreading can therefore amplify a few-fold difference in binding lifetime into a nearly switch-like decision.
- **Checking in computation**: rejection sampling and Best-of-N in LLM inference, and check-and-retry in hardware, likewise spend extra computation and tolerate discarded candidates to raise reliability. Standard [speculative decoding](https://arxiv.org/abs/2211.17192) keeps the output distribution identical to the target model; a rejection by the target model discards a draft token, which is not fully isomorphic to kinetic proofreading.
- **Relation to [Landauer's principle](../landauer-principle/)**: [Landauer's principle](../landauer-principle/) says that erasing information must dissipate energy. Kinetic proofreading says that, to push recognition accuracy past the thermodynamic-equilibrium ceiling, a system must keep consuming free energy and remain in a nonequilibrium steady state.

## References {#references}

1. Hopfield, J. J. (1974). Kinetic Proofreading: A New Mechanism for Reducing Errors in Biosynthetic Processes Requiring High Specificity. PNAS, 71(10), 4135–4139. [PNAS](https://www.pnas.org/doi/10.1073/pnas.71.10.4135)
2. Ninio, J. (1975). Kinetic amplification of enzyme discrimination. Biochimie, 57(5), 587–595. [ScienceDirect](https://www.sciencedirect.com/science/article/abs/pii/S0300908475801398)
3. Hopfield, J. J., Yamane, T., Yue, V., & Coutts, S. M. (1976). Direct experimental evidence for kinetic proofreading in amino acylation of tRNAIle. PNAS, 73(4), 1164–1168. [PNAS](https://www.pnas.org/doi/10.1073/pnas.73.4.1164)
4. McKeithan, T. W. (1995). Kinetic proofreading in T-cell receptor signal transduction. PNAS, 92(11), 5042–5046. [PNAS](https://www.pnas.org/doi/10.1073/pnas.92.11.5042)
5. Murugan, A., Huse, D. A., & Leibler, S. (2012). Speed, dissipation, and error in kinetic proofreading. PNAS, 109(30), 12034–12039. [PNAS](https://www.pnas.org/doi/10.1073/pnas.1119911109)
6. Banerjee, K., Kolomeisky, A. B., & Igoshin, O. A. (2017). Elucidating interplay of speed and accuracy in biological error correction. PNAS, 114(20), 5183–5188. [PNAS](https://www.pnas.org/doi/10.1073/pnas.1614838114)
