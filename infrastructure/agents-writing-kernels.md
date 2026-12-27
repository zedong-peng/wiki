---
layout: concept
areas: [infrastructure]
title: Agents writing kernels
---

[KernelBench][kernelbench-2025] asks a model to rewrite 250 PyTorch workloads as faster GPU kernels. When it came out, frontier reasoning models matched PyTorch's speed in under 20% of cases. Meta's [KernelEvolve][kernelevolve-2025] searches over kernels in Triton, CuTe DSL and lower-level languages for NVIDIA and AMD GPUs and Meta's own accelerators, and writes correct kernels for all 250 KernelBench problems. [KDA][kda-2026] (Kernel Design Agents), from NVlabs, turns a serving engine's bottlenecks into tasks, each with its workloads, a baseline and accuracy targets. Agents work on them in parallel on shared GPUs, and an isolated judge checks each kernel and measures its speedup. On B300 GPUs, its kernels made serving 1.13 to 1.42 times faster per output token than [SGLang](../serving/), and 53 of its pull requests have been merged into projects such as SGLang and FlashInfer. Its first lesson: implementation is cheap, but defining and evaluating the task is precious.

Speed on one kernel can mislead. [FastKernels][fastkernels-2026] scores kernels inside the models they come from. Kernel speedups of 1.6 to 6.6 times shrank to at most 1.25 times end to end, only 20% of the winning sets of kernels ran correctly as they were, and Claude Code, which matched or beat KDA on kernels alone, scored half as well as KDA end to end. [Atrex-Bench][atrex-bench-2026] takes 30 operators and 440 shapes from production inference traces and gives each a roofline ceiling, the most the hardware allows. The best model on its own reached about 10% of it, and much of the apparent pass rate came from falling back to PyTorch.

{% include refs.md %}
