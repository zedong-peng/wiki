---
layout: concept
areas: [infrastructure]
title: Accelerator benchmarks
---

- [InferenceX][inferencex-2025] runs the same models through [serving stacks](../#serving) such as SGLang and vLLM on about twenty kinds of accelerators, and keeps measuring as the software changes. Every result links to its public run.
- [OperatorX][operatorx-2026], in the same repository, times one operator at a time on NVIDIA and AMD GPUs.
- [FlagPerf][flagperf-2022] tests Chinese chips, one at a time and offline, not serving.

None of them continuously measures serving on Chinese accelerators; that direction is open.

## Zedong's take: benchmarks to hill-climb

> InferenceX is well suited to hill climbing: give AI an infra idea to check, such as a megakernel. You see at a glance how far you are from SGLang and vLLM, and it covers many kinds of cards. OperatorX should be useful too. Once you find a benchmark that people actually use, or build one yourself, AI can hill-climb it on its own. My research right now is entirely finding and building benchmarks.
>
> If formal verification of infra can be made to work, it is like proving the Riemann hypothesis: recursive self-improvement is enough. It amounts to a 100% faithful simulator. With real machines to run on, though, that setting may be a toy. Then again, a formal proof can find the theoretical upper bound.

The sources add two cautions. [Formal verification](../../formal-verification/) of kernels works today, but it assumes a model of the GPU and says nothing about top speed; the nearest thing to an upper bound is [Atrex-Bench](../agents-writing-kernels/)'s hardware ceiling. And gains on single kernels [shrink sharply end to end](../agents-writing-kernels/).

{% include refs.md %}
