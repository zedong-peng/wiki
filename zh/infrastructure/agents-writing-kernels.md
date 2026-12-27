---
layout: concept
areas: [infrastructure]
title: Agent 写 kernel
---

[KernelBench][kernelbench-2025] 让模型把 250 个 PyTorch 工作负载改写成更快的 GPU kernel。刚发布时，前沿推理模型只有不到 20% 的情况能追平 PyTorch 的速度。Meta 的 [KernelEvolve][kernelevolve-2025] 在 Triton、CuTe DSL 和更底层的语言里搜索 kernel，面向 NVIDIA、AMD GPU 和 Meta 自己的加速器，KernelBench 的 250 道题全部写出了正确的 kernel。NVlabs 的 [KDA][kda-2026]（Kernel Design Agents）把推理引擎的瓶颈变成任务，每个任务定好工作负载、基线和精度要求；多个 agent 在共享的 GPU 上并行优化，一个隔离的评审检查每个 kernel 并测出加速比。在 B300 上，它的 kernel 让推理服务每个输出 token 的耗时比 [SGLang](../serving/) 快 1.13 到 1.42 倍，用它写的 53 个 pull request 已经合进 SGLang、FlashInfer 等项目。它总结的第一条经验：实现很便宜，定义任务和评测才珍贵。

单个 kernel 的速度会骗人。[FastKernels][fastkernels-2026] 把 kernel 放回它所在的模型里打分：单个 kernel 1.6 到 6.6 倍的加速，放到整个模型里最多只剩 1.25 倍；胜出的 kernel 组合只有 20% 能原样正确运行；Claude Code 在单个 kernel 上追平或超过 KDA，端到端得分却只有 KDA 的一半。[Atrex-Bench][atrex-bench-2026] 从生产环境的推理记录里取了 30 个算子、440 种形状，给每个算一条 roofline 上限，也就是硬件允许的最快速度。最好的模型单独做只达到上限的约 10%，看上去的通过率很大一部分来自退回 PyTorch 实现。

{% include refs.md %}
