---
layout: concept
areas: [infrastructure]
title: Agents writing kernels
---

Agents can now write correct GPU kernels, and some are used in real projects. The harder part is choosing the task and measuring the result.

- [KernelBench][kernelbench-2025] asks for faster versions of 250 PyTorch workloads. At its release, frontier models matched PyTorch's speed in under 20% of cases.
- [KernelEvolve][kernelevolve-2025], from Meta, later wrote correct kernels for all 250.
- [KDA][kda-2026], from NVlabs, turns a serving engine's bottlenecks into tasks for agents. It made serving 1.13 to 1.42 times faster than [SGLang](../serving/), and 53 of its pull requests have been merged. Its first lesson: implementation is cheap, but defining and evaluating the task is precious.

Speed on one kernel can mislead. In [FastKernels][fastkernels-2026], speedups of 1.6 to 6.6 times shrank to at most 1.25 times in the whole model. [Atrex-Bench][atrex-bench-2026] compares kernels with the most the hardware allows, and the best model on its own reached about 10% of it.

{% include refs.md %}
