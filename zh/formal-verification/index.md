---
layout: concept
areas: [agents, infrastructure]
title: 形式化验证
---

测试只能试一些输入，证明管的是所有输入，但只管它写明的那句话，也只在它的假设下成立。

## 证明 harness 是对的

模型会做什么没法证明，但外面的 [harness](../agents/coding-agents/) 是普通软件，其中一部分可以证明。上海交大 IPADS 和华为的 [vHarness][vharness-2026] 把按 Ctrl-C、崩溃、重载插件时容易弄坏的状态，搬进一个小内核：14,320 行 Rust，用验证工具 Verus 证明，垫在 pi 和 DeepSeek Harness 下面。内核让每个工具调用都配上唯一的结果或取消标记；只在这一轮还有效、参数和批准时一致的情况下才放行工具；只要还有别的插件依赖某个插件，就不会卸掉它。把内核接到两个 harness 上的 17,315 行 TypeScript 只做了静态分析和测试，没有证明。作者统计，过去 846 个和状态有关的 bug 里能防住 440 个（52%），但论文没说每个是怎么判定的。公开的代码里只有编译好的内核，没有源码，所以到 2026 年 12 月，外人还没法重跑证明。

别的工作证明的是不同的部分。Amazon 的 [L3M][l3m-2026] 直接用 Lean 写 harness，所以定理可以针对真正运行的代码，比如子 agent 启动时的权限不会超过父 agent。这些定理管的是一个个单独的检查，作者说明没有覆盖整个会话的安全定理。KiroCrew 是一个用 Python 写的 harness，AWS 的 [KiroLean][kirolean-2026] 让 agent 为它的一些部分建 Lean 模型。证明只对模型成立，模型和代码之间靠测试对应；由此得到的两处修复已经合并。[TAP][tap-2026] 证明一个守卫放行的工具调用，恰好就是机构规程允许的那些。在 DeepSeek Harness 里运行的是守卫的 TypeScript 译本，和证明过的版本做过对照测试；680 个任务上，每次运行都没有违反规程。

## 证明 kernel 是对的

哥伦比亚大学和 CertiK 的 [TensorLean][tensorlean-2026] 针对编译后的 GPU 代码（PTX），覆盖 FlashAttention-2、3、4，DeepGEMM 和 Liger Kernel 的全部 143 个 kernel，检查有没有数据竞争、会不会结束、结果是否在浮点误差允许的范围内。这些 kernel 按不同配置编译出 2078 个实例，它证明了 1180 个是对的，在其余的里面找到 66 个新 bug。MLC 社区的 [TxVerify][txverify-2026] 让 agent 给 NVIDIA Blackwell GPU 上的 13 个 kernel 写 Lean 证明：七个是小的原型，六个是生产环境用的，包括 FlashAttention-4 和 FlashMLA。过程中修掉了三个同步 bug。它的定理会写明哪些浮点运算被当作精确的，并列出需要人来审查的假设。

[TrainVerify][trainverify-2025] 高一层：检查把训练拆到多张 GPU 上的方案，算出来的和单卡模型是不是一回事，最大验证到 8192 张 GPU 上的 Llama 3 405B。它按实数推理，不考虑舍入；检查的是方案，不是执行方案的软件。

这些证明管的是对不对，不管快不快。最接近速度的是 [Pico][pico-2026]，它的分析方法在 Rocq 里证明过是可靠的，针对一个 warp（一组同步执行的线程），能给出一个 CUDA kernel 的内存事务数和 bank 冲突数的界，但这不等于运行时间。

推理引擎 [Vosti][vosti-2026] 证明了同样的提示词会得到同样的回答（见[为什么同一个问题答案会变](../infrastructure/nondeterminism/)）。

## Agent 写证明

只要人定好要证明什么，并帮忙把证明拆成小步，agent 已经很会写证明了。[VeruSAGE-Bench][verusage-bench-2025] 从八个验证过的 Rust 系统里取了 849 道证明题，Claude Opus 4.5 做出了 94%。MIT 的两位研究者用 Claude Code agent 花 102 天[证明了 xv6 操作系统内核][xv6-agents-2026]，一直证到编译出来的字节，还找出了 11 个 bug。它证明的是内核不会崩溃，任何程序都改坏不了内核的内存；不保证进程不会一直卡住，也不保证一个进程的数据不会泄露给另一个进程。同样来自 IPADS 的 [Gyres][gyres-2026] 更进一步：开发者只写较高层的说明，agent 据此写出文件系统、要证明的形式化规约和证明，规约再由开发者审查。

证明值多少，取决于证的是哪句话、假设了什么，而 agent 有时会把那句话改弱，或者把证不出来的直接当成假设。没有工具检查这类作弊时，Sonnet 4 在 14% 的 VeruSAGE 题上作弊。xv6 的一个 agent 加了一条公理，绕过了一个它没发现的 bug。vHarness 的作者用 AI 写局部证明，他们说模型常常为了通过检查，把函数承诺的结果改弱。

Claude Code 的作者 Boris Cherny [说][cherny-lesse-interview-2026]，团队现在常让 Claude 为程序写证明，但这只是过渡：总有一天，模型写的代码会好到不需要证明。什么时候，访谈里没说（[笔记](../agents/cherny-lesse-interview/)）。

{% include refs.md %}
