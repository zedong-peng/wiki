---
layout: concept
areas: [infrastructure]
title: 加速器基准
---

- [InferenceX][inferencex-2025] 把同样的模型放进 SGLang、vLLM 等[推理框架](../serving/)，在约二十种加速卡上跑，并且随着软件更新一直测下去。每个结果都能链接到公开的运行记录。
- [OperatorX][operatorx-2026] 在同一个仓库里，一次只测一个算子，针对 NVIDIA 和 AMD GPU。
- [FlagPerf][flagperf-2022] 测国产芯片，但只测单颗芯片的离线性能，不测推理服务。

它们都没有持续测国产卡上的推理服务，这个方向还空着。

## Zedong 的看法：拿基准来 hill climb

> 很适合用来 hill climb，给 AI 验证些 infra 的想法，比如在 InferenceX 验证 megakernel。一眼能看出来和 SGLang、vLLM 差距多大，并且卡种类也全。OperatorX 应该也有用。benchmark 找到了主流用的，或者自己搭完，就可以给 AI 自己 hill climb 了。我现在 research 完全是在找和搭 benchmark。
>
> 如果 infra 形式化验证能搞好，那确实就和证明黎曼猜想一样，RSI 就行了，感觉就是搞 100% 仿真器一样。但是有真机器跑，可能这个场景就比较玩具。也不好说，形式化证明就可以找到理论上的上界。

从资料看，有两点要注意。kernel 的[形式化验证](../../formal-verification/)现在已经能做，但它假设了一套 GPU 的行为，也不管最快能有多快；最接近上界的是 [Atrex-Bench](../agents-writing-kernels/) 按硬件算出的上限。另外，单个 kernel 的提升放到端到端会[大幅缩水](../agents-writing-kernels/)。

{% include refs.md %}
