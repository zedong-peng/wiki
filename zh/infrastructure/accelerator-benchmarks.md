---
layout: concept
areas: [infrastructure]
title: 加速器基准
---

[InferenceX][inferencex-2025] 是 SemiAnalysis 做的，2025 年 10 月以 InferenceMAX 的名字上线。它把同样的模型放进 SGLang、vLLM、TensorRT-LLM 等[推理框架](../serving/)，在约二十种加速卡上跑，从 NVIDIA H100 到 Google TPU7x、Amazon Trainium3，并且随着软件更新一直测下去。每个数据点都来自一次在真机上跑的公开 GitHub Actions 任务，配方、日志和产物都有链接。同一个仓库里的 [OperatorX][operatorx-2026] 一次只测一个算子，比如一个 GEMM、一层混合专家或一个注意力模块，通过 vLLM 自己的层在 NVIDIA 和 AMD GPU 上计时，形状取自真实模型。

国产加速卡基本不在这些基准里。InferenceX 用它的微基准测过华为昇腾 950PR，OperatorX 有一个单独的脚本在它上面测 GEMM，但不在常规测试里。智源和芯片厂商一起做的 [FlagPerf][flagperf-2022] 测昆仑芯、天数智芯、沐曦、昇腾等国产芯片：厂商只能改和硬件强相关的代码，比如通信和 batch size，测试代码全部开源；但它测的是单颗芯片的离线性能，不测集群，也不测推理服务。这些基准都没有像 InferenceX 测 NVIDIA 和 AMD 那样持续测国产卡上的推理服务，这个方向还空着。

## Zedong 的看法：拿基准来 hill climb

> 很适合用来 hill climb，给 AI 验证些 infra 的想法，比如在 InferenceX 验证 megakernel。一眼能看出来和 SGLang、vLLM 差距多大，并且卡种类也全。OperatorX 应该也有用。benchmark 找到了主流用的，或者自己搭完，就可以给 AI 自己 hill climb 了。我现在 research 完全是在找和搭 benchmark。
>
> 如果 infra 形式化验证能搞好，那确实就和证明黎曼猜想一样，RSI 就行了，感觉就是搞 100% 仿真器一样。但是有真机器跑，可能这个场景就比较玩具。也不好说，形式化证明就可以找到理论上的上界。

原文能支持的部分：InferenceX 确实把 SGLang、vLLM 等框架放在约二十种加速卡上对比，[megakernel](../faster-computation/) 也是拿 vLLM 和 SGLang 做的对照。[形式化验证](../../formal-verification/)已经能用在生产环境的 kernel 上，TensorLean 和 TxVerify 就是例子，但它们各自依赖一套对 GPU 行为的形式化描述，这套描述和真实硬件一致只是假设，没有证明。这里没有工作证明一个 kernel 最快能有多快。最接近上界的是 [Atrex-Bench](../agents-writing-kernels/) 的 roofline 上限，它来自硬件的算力和带宽，不是证明出来的。[FastKernels](../agents-writing-kernels/) 提醒，只在算子上 hill climb 要小心：单个 kernel 的提升放到端到端会大幅缩水。

{% include refs.md %}
