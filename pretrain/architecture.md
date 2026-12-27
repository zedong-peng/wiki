---
layout: concept
areas: [pretrain]
title: Architecture
---

Attention in a Transformer lets every word look at all the words before it, so long texts are slow. One alternative keeps what has been read in a state. [Mamba][mamba-2023] decides from the current word what to keep and what to forget, and its cost grows only linearly with length; the 3-billion-parameter version matches Transformers twice its size. [Gated DeltaNet][gated-deltanet-2025] combines two ways to change the state, one that clears it quickly and one that edits a single item, and beats Mamba2 on several benchmarks.

[mHC][mhc-2025] changes the residual connections. Making them wider and more varied helps, but training becomes unstable and hard to scale; mHC constrains the connections to fix this.

{% include refs.md %}
