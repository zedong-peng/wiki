---
layout: concept
areas: [infrastructure]
title: Why the same question gets different answers
---

Even with randomness turned off, the same question can get different answers. [Thinking Machines][tml-nondeterminism-2025] found the main reason: the number of requests a [server](../serving/) handles together varies, and the computed numbers differ slightly with it. Make the computation independent of that number, and the answer is the same every time.

[Vosti][vosti-2026], an inference engine for one GPU, comes with a [proof](../../formal-verification/) of this. The proof says that the answers agree, not that they are right. The guarantee can cost speed: in an agent-like workload, Vosti is slower than the default modes of vLLM and SGLang.

{% include refs.md %}
