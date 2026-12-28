---
layout: concept
areas: [infrastructure]
title: Agent 写 kernel
---

Agent 已经能写出正确的 GPU kernel，有些还用进了真实项目。更难的是选对任务、测准结果。

- [KernelBench][kernelbench-2025] 要求把 250 个 PyTorch 工作负载写得更快。刚发布时，前沿模型只有不到 20% 的情况能追平 PyTorch。
- Meta 的 [KernelEvolve][kernelevolve-2025] 后来给全部 250 个都写出了正确的 kernel。
- NVlabs 的 [KDA][kda-2026] 把推理引擎的瓶颈变成任务交给 agent，让推理服务比 [SGLang](../serving/) 快 1.13 到 1.42 倍，53 个 pull request 已经合并。它的第一条经验：实现很便宜，定义任务和评测才珍贵。

单个 kernel 的速度会骗人。在 [FastKernels][fastkernels-2026] 里，1.6 到 6.6 倍的加速放到整个模型里最多只剩 1.25 倍。[Atrex-Bench][atrex-bench-2026] 拿 kernel 和硬件允许的最快速度比，最好的模型单独做只达到约 10%。

{% include refs.md %}
