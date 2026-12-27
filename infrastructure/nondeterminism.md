---
layout: concept
areas: [infrastructure]
title: Why the same question gets different answers
---

Even with randomness turned off, the same question can get different answers. [Thinking Machines][tml-nondeterminism-2025] found the main reason: the number of requests a [server](../serving/) handles together varies, and the computed numbers differ slightly with it. Make the computation independent of that number, and the answer is the same every time.

[Vosti][vosti-2026], from Duke, is an inference engine for one GPU that comes with a [proof](../../formal-verification/) of this: for a fixed model and setup, the same prompt gives the same bits however requests are batched or cached. The proof says that the answers agree, not that they are right. Vosti writes its output 1.36 to 3.19 times as fast as vLLM's batch-invariant modes, but it reads the prompt more slowly, and in an agent-like workload it is slower than the default modes of vLLM and SGLang and than SGLang's own deterministic modes.

{% include refs.md %}
