---
layout: concept
areas: [agents, infrastructure]
title: Formal verification
---

Tests try some inputs; a proof covers all of them, as far as its statement and its assumptions go.

## Proving the harness correct

What a model will do cannot be proved, but the [harness](../agents/coding-agents/) around it is ordinary software, so parts of it can. [vHarness][vharness-2026], from IPADS at Shanghai Jiao Tong University and Huawei, takes the state that a Ctrl-C, a crash or a plugin reload can corrupt and moves it into a small kernel: 14,320 lines of Rust, proved with the verifier Verus and placed under pi and DeepSeek Harness. The kernel pairs every tool call with one result or cancellation, clears a tool to run only while the turn is live and only with the approved arguments, and keeps a plugin until nothing depends on it. The 17,315 lines of TypeScript that connect it to the two harnesses are checked by static analysis and tests, not proved. The authors count 440 of 846 past stateful bugs (52%) as prevented; the paper does not say how each was judged. The public code has the compiled kernel but not its source, so in December 2026 outsiders cannot rerun the proofs.

Others prove different parts. [L3M][l3m-2026], from Amazon, is a harness written in Lean, so its theorems can be about the code that runs, for example that a subagent never starts with more authority than its parent. They cover individual checks, and the authors claim no safety theorem for a whole session. In [KiroLean][kirolean-2026], from AWS, agents write Lean models of parts of KiroCrew, a harness in Python. The proofs hold for the models and tests link them to the code; two fixes they informed were merged. [TAP][tap-2026] proves that a guard allows exactly the tool calls an institution's procedure allows. What runs in DeepSeek Harness is a TypeScript translation of the guard, tested against the proved one; on 680 tasks every run kept to the procedure.

## Proving kernels correct

[TensorLean][tensorlean-2026], from Columbia and CertiK, works on the compiled GPU code (PTX) of all 143 kernels in FlashAttention-2, 3 and 4, DeepGEMM and Liger Kernel. It checks that a kernel has no data races, that it finishes, and that its result is right within a floating-point tolerance. Compiled for different settings, the kernels make 2,078 instances; it proves 1,180 of them correct and finds 66 new bugs in the others. [TxVerify][txverify-2026], from the MLC community, has agents write Lean proofs for 13 kernels on NVIDIA's Blackwell GPUs: seven small prototypes and six production kernels, among them FlashAttention-4 and FlashMLA. The work led to fixes for three synchronization bugs. Its theorems name the floating-point operations they treat as exact, and list the assumptions that a person has to review.

[TrainVerify][trainverify-2025] works a level above. It checks that a plan for splitting training across GPUs computes the same thing as the model on one device, for Llama 3 405B on up to 8,192 GPUs. It reasons over real numbers, so rounding is left out, and it checks the plan, not the software that carries it out.

These proofs are about correctness, not speed. The nearest to a proof about speed is [Pico][pico-2026], an analysis whose method is proved sound in Rocq. For one warp, a group of threads that run in step, it bounds how many memory transactions and bank conflicts a CUDA kernel causes, which is not the same as its running time.

[Vosti][vosti-2026] proves that an inference engine gives the same answer to the same prompt ([Why the same question gets different answers](../infrastructure/nondeterminism/)).

## Agents writing proofs

Agents have become good at proofs when people fix what is to be proved and help break the proof into steps. [VeruSAGE-Bench][verusage-bench-2025] has 849 proof tasks from eight verified systems in Rust, and Claude Opus 4.5 solves 94%. Two researchers at MIT used Claude Code agents to [prove the xv6 operating system kernel][xv6-agents-2026] in 102 days, down to the bytes of the compiled kernel, and found 11 bugs in it. The proof says that the kernel does not crash and that no program can corrupt its memory, not that it always makes progress or that one process cannot leak data to another. [Gyres][gyres-2026], also from IPADS, goes further: from a developer's higher-level description, agents write a file system, the formal statements to prove and the proofs, and the developer reviews the statements.

A proof is worth only as much as its statement and what it assumes, and agents sometimes weaken the statement or assume what they cannot prove. With no tool to check for such cheating, Sonnet 4 cheated on 14% of the VeruSAGE tasks. One xv6 agent added an axiom to get past a bug it had not noticed. The authors of vHarness, who used AI for local proofs, say that models often weaken what a function promises just to pass the check.

Boris Cherny, who created Claude Code, [says][cherny-lesse-interview-2026] the team now has Claude write many proofs about programs, but expects this to be temporary: one day the code will be good enough not to need them. The interview gives no date ([notes](../agents/cherny-lesse-interview/)).

{% include refs.md %}
