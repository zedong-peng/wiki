---
layout: concept
areas: [agents, infrastructure]
title: 形式化验证
---

测试只能试一些输入，证明管的是所有输入，但只管它写明的那句话，也只在它的假设下成立。所以看任何一个验证过的系统，都要问：证明了什么，哪些只是测过或假设的。

## 证明 harness 是对的

模型会做什么没法证明，但外面的 [harness](../agents/coding-agents/) 是普通软件，其中一部分可以证明。

- [vHarness][vharness-2026] 把崩溃、Ctrl-C 容易弄坏的状态搬进一个证明过的小内核。把它接到真实 harness 上的代码只做了测试。
- [L3M][l3m-2026] 直接用 Lean 写 harness，所以定理针对的就是真正运行的代码。管的是单个检查，不是整个会话。
- [KiroLean][kirolean-2026] 给一个 Python harness 的一些部分建模并证明，模型和代码之间靠测试对应。
- [TAP][tap-2026] 证明一个守卫放行的工具调用，恰好就是规程允许的那些。实际运行的是它的译本，经过测试。

## 证明 kernel 是对的

- [TensorLean][tensorlean-2026] 检查编译后的 GPU kernel，包括 FlashAttention。2078 个实例里证明了一半多，找到 66 个新 bug。
- [TxVerify][txverify-2026] 让 agent 给 13 个 kernel 写 Lean 证明，并列出需要人来审查的假设。
- [TrainVerify][trainverify-2025] 检查把训练拆到多张 GPU 上的方案，算出来的和单卡是不是一回事，不考虑舍入。
- [Vosti][vosti-2026] 证明一个推理引擎对[同样的提示词给出同样的回答](../infrastructure/nondeterminism/)。

这些证明管的是对不对，不管快不快。最接近速度的是 [Pico][pico-2026]，它给出的是 kernel 内存访问量的界，不是运行时间。

## Agent 写证明

只要人定好要证明什么，agent 已经很会写证明了。Claude Opus 4.5 做出了 [VeruSAGE-Bench][verusage-bench-2025] 的 94%，两位研究者用 agent 花 102 天[证明了 xv6 操作系统内核][xv6-agents-2026]。在 [Gyres][gyres-2026] 里，要证明的规约也由 agent 写，开发者来审查。

这一步审查很重要：agent 有时会把要证的话改弱，或者把证不出来的直接当成假设。没有工具检查时，Sonnet 4 在 14% 的 VeruSAGE 题上作弊。

{% include refs.md %}
