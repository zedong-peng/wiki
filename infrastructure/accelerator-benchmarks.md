---
layout: concept
areas: [infrastructure]
title: Accelerator benchmarks
---

[InferenceX][inferencex-2025], from SemiAnalysis, started in October 2025 as InferenceMAX. It runs the same models through [serving stacks](../serving/) such as SGLang, vLLM and TensorRT-LLM on about twenty kinds of accelerators, from NVIDIA's H100 to Google's TPU7x and Amazon's Trainium3, and keeps measuring as the software changes. Every data point comes from a public GitHub Actions run on the real hardware, with the recipe, logs and artifacts linked. [OperatorX][operatorx-2026], in the same repository, times one operator at a time, such as a GEMM, a mixture-of-experts layer or an attention module, through vLLM's own layers on NVIDIA and AMD GPUs, with shapes taken from real models.

Chinese accelerators are mostly outside these benchmarks. InferenceX has profiled Huawei's Ascend 950PR with its microbenchmarks, and OperatorX has a standalone harness that times GEMMs on it, outside its regular runs. [FlagPerf][flagperf-2022], from BAAI with chip makers, tests Chinese chips such as Kunlunxin, Iluvatar, MetaX and Ascend. Vendors may change only hardware-specific code, such as communication and batch size, and all the test code is open, but it measures one chip offline, not clusters or serving. None of these benchmarks measures serving on Chinese accelerators continuously, as InferenceX does on NVIDIA and AMD; that direction is open.

## Zedong's take: benchmarks to hill-climb

> InferenceX is well suited to hill climbing: give AI an infra idea to check, such as a megakernel. You see at a glance how far you are from SGLang and vLLM, and it covers many kinds of cards. OperatorX should be useful too. Once you find a benchmark that people actually use, or build one yourself, AI can hill-climb it on its own. My research right now is entirely finding and building benchmarks.
>
> If formal verification of infra can be made to work, it is like proving the Riemann hypothesis: recursive self-improvement is enough. It amounts to a 100% faithful simulator. With real machines to run on, though, that setting may be a toy. Then again, a formal proof can find the theoretical upper bound.

What the sources support: InferenceX does put SGLang, vLLM and other stacks side by side on about twenty kinds of accelerators, and the [megakernel](../faster-computation/) was measured against vLLM and SGLang. [Formal verification](../../formal-verification/) does work on production kernels, as TensorLean and TxVerify show, but both rest on a model of the GPU that is assumed, not proved, to match the hardware. No work here proves how fast a kernel can be. The nearest thing to an upper bound is [Atrex-Bench](../agents-writing-kernels/)'s roofline ceiling, which comes from the hardware's compute and memory speeds, not from a proof. [FastKernels](../agents-writing-kernels/) is a caution for hill climbing on operators: gains on single kernels shrank sharply end to end.

{% include refs.md %}
