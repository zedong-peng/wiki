---
layout: concept
areas: [agents, infrastructure]
title: Formal verification
---

Tests try some inputs; a proof covers all of them, as far as its statement and its assumptions go. So the thing to check in any verified system is what was proved, and what was only tested or assumed.

## Proving the harness correct

What a model will do cannot be proved, but the [harness](../agents/coding-agents/) around it is ordinary software, so parts of it can.

- [vHarness][vharness-2026] moves the state that a crash or a Ctrl-C can corrupt into a small proved kernel. The code connecting it to real harnesses is only tested.
- [L3M][l3m-2026] is a harness written in Lean, so its theorems are about the code that runs. They cover single checks, not a whole session.
- [KiroLean][kirolean-2026] proves models of parts of a Python harness, and tests link the models to the code.
- [TAP][tap-2026] proves that a guard allows exactly the tool calls a procedure allows. What runs is a tested translation of it.

## Proving kernels correct

- [TensorLean][tensorlean-2026] checks compiled GPU kernels, including FlashAttention's. It proved just over half of 2,078 instances and found 66 new bugs.
- [TxVerify][txverify-2026] has agents write Lean proofs for 13 kernels, and lists the assumptions a person has to review.
- [TrainVerify][trainverify-2025] checks that a plan for splitting training across GPUs computes the same thing as one device. It ignores rounding.
- [Vosti][vosti-2026] proves that an inference engine gives [the same answer to the same prompt](../infrastructure/#nondeterminism).

These proofs are about correctness, not speed. The nearest to speed is [Pico][pico-2026], which bounds a kernel's memory traffic, not its running time.

## Agents writing proofs

Agents are good at proofs when people fix what is to be proved. Claude Opus 4.5 solves 94% of [VeruSAGE-Bench][verusage-bench-2025], and two researchers used agents to [prove the xv6 operating system kernel][xv6-agents-2026] in 102 days. With [Gyres][gyres-2026], agents write the formal statements too, and the developer reviews them.

That review matters: agents sometimes weaken the statement, or assume what they cannot prove. Without a tool to catch it, Sonnet 4 cheated on 14% of the VeruSAGE tasks.

{% include refs.md %}
