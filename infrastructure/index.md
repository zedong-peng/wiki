---
layout: topic
area: infrastructure
title: Infrastructure
---

How to run models faster and for less.

## Serving

For every word it writes, a model uses results it has already computed. They are kept in the KV cache, which takes a lot of GPU memory. [vLLM][vllm-2023] manages it in pages, as an operating system does with memory, so almost nothing is wasted and throughput rises 2 to 4 times. [SGLang][sglang-2024] lets requests reuse the same cache, which suits programs that call a model again and again, such as agents. [DistServe][distserve-2024] puts reading the input and writing the output on different GPUs, so that they do not slow each other down.

## Faster computation

[FlashAttention][flashattention-2022] moves less data between the slow and the fast memory of a GPU; the result of attention is the same, and GPT-2 trains 3 times faster. In [Speculative Decoding][speculative-decoding-2023], a small model guesses several words and the large one checks them in one go: the output is the same, 2 to 3 times faster. [AWQ][awq-2024] compresses the weights, after finding that protecting the most important 1% of them greatly reduces the error.

Serving engines split a model's forward pass into about a hundred small kernels, and the GPU idles between them. A [megakernel][megakernel-2025] merges the whole pass into one. For Llama-1B writing a single sequence on an H100, vLLM and SGLang use at most 50% of the memory bandwidth; the megakernel uses 78% and is over 1.5 times faster.

## Benchmarks

[InferenceX][inferencex-2025], from SemiAnalysis, started in October 2025 as InferenceMAX. It runs the same models through serving stacks such as SGLang, vLLM and TensorRT-LLM on about twenty kinds of accelerators, from NVIDIA's H100 to Google's TPU7x and Amazon's Trainium3, and keeps measuring as the software changes. Every data point comes from a public GitHub Actions run on the real hardware, with the recipe, logs and artifacts linked. [OperatorX][operatorx-2026], in the same repository, times one operator at a time, such as a GEMM, a mixture-of-experts layer or an attention module, through vLLM's own layers on NVIDIA and AMD GPUs, with shapes taken from real models.

Chinese accelerators are mostly outside these benchmarks. InferenceX has profiled Huawei's Ascend 950PR with its microbenchmarks, and OperatorX has a standalone harness that times GEMMs on it, outside its regular runs. [FlagPerf][flagperf-2022], from BAAI with chip makers, tests Chinese chips such as Kunlunxin, Iluvatar, MetaX and Ascend. Vendors may change only hardware-specific code, such as communication and batch size, and all the test code is open, but it measures one chip offline, not clusters or serving. None of these benchmarks measures serving on Chinese accelerators continuously, as InferenceX does on NVIDIA and AMD; that direction is open.

## Agents writing kernels

[KernelBench][kernelbench-2025] asks a model to rewrite 250 PyTorch workloads as faster GPU kernels. When it came out, frontier reasoning models matched PyTorch's speed in under 20% of cases. Meta's [KernelEvolve][kernelevolve-2025] searches over kernels in Triton, CuTe DSL and lower-level languages for NVIDIA and AMD GPUs and Meta's own accelerators, and writes correct kernels for all 250 KernelBench problems. [KDA][kda-2026] (Kernel Design Agents), from NVlabs, turns a serving engine's bottlenecks into tasks, each with its workloads, a baseline and accuracy targets. Agents work on them in parallel on shared GPUs, and an isolated judge checks each kernel and measures its speedup. On B300 GPUs, its kernels made serving 1.13 to 1.42 times faster per output token than SGLang, and 53 of its pull requests have been merged into projects such as SGLang and FlashInfer. Its first lesson: implementation is cheap, but defining and evaluating the task is precious.

Speed on one kernel can mislead. [FastKernels][fastkernels-2026] scores kernels inside the models they come from. Kernel speedups of 1.6 to 6.6 times shrank to at most 1.25 times end to end, only 20% of the winning sets of kernels ran correctly as they were, and Claude Code, which matched or beat KDA on kernels alone, scored half as well as KDA end to end. [Atrex-Bench][atrex-bench-2026] takes 30 operators and 440 shapes from production inference traces and gives each a roofline ceiling, the most the hardware allows. The best model on its own reached about 10% of it, and much of the apparent pass rate came from falling back to PyTorch.

## Proving kernels correct

Tests try some inputs; a proof covers all of them. [TensorLean][tensorlean-2026], from Columbia and CertiK, works on the compiled GPU code (PTX) of all 143 kernels in FlashAttention-2, 3 and 4, DeepGEMM and Liger Kernel. It checks that a kernel has no data races, that it finishes, and that its result is right within a floating-point tolerance. Compiled for different settings, the kernels make 2,078 instances; it proves 1,180 of them correct and finds 66 new bugs in the others. [TxVerify][txverify-2026], from the MLC community, has agents write Lean proofs for 13 kernels on NVIDIA's Blackwell GPUs: seven small prototypes and six production kernels, among them FlashAttention-4 and FlashMLA. The work led to fixes for three synchronization bugs. Its theorems name the floating-point operations they treat as exact, and list the assumptions that a person has to review.

[TrainVerify][trainverify-2025] works a level above. It checks that a plan for splitting training across GPUs computes the same thing as the model on one device, for Llama 3 405B on up to 8,192 GPUs. It reasons over real numbers, so rounding is left out, and it checks the plan, not the software that carries it out.

These proofs are about correctness, not speed. The nearest to a proof about speed is [Pico][pico-2026], an analysis whose method is proved sound in Rocq. For one warp, a group of threads that run in step, it bounds how many memory transactions and bank conflicts a CUDA kernel causes, which is not the same as its running time.

## Zedong's take: benchmarks to hill-climb

> InferenceX is well suited to hill climbing: give AI an infra idea to check, such as a megakernel. You see at a glance how far you are from SGLang and vLLM, and it covers many kinds of cards. OperatorX should be useful too. Once you find a benchmark that people actually use, or build one yourself, AI can hill-climb it on its own. My research right now is entirely finding and building benchmarks.
>
> If formal verification of infra can be made to work, it is like proving the Riemann hypothesis: recursive self-improvement is enough. It amounts to a 100% faithful simulator. With real machines to run on, though, that setting may be a toy. Then again, a formal proof can find the theoretical upper bound.

What the sources support: InferenceX does put SGLang, vLLM and other stacks side by side on about twenty kinds of accelerators, and the megakernel above was measured against vLLM and SGLang. Formal verification does work on production kernels, as TensorLean and TxVerify show, but both rest on a model of the GPU that is assumed, not proved, to match the hardware. No work here proves how fast a kernel can be. The nearest thing to an upper bound is Atrex-Bench's roofline ceiling, which comes from the hardware's compute and memory speeds, not from a proof. FastKernels is a caution for hill climbing on operators: gains on single kernels shrank sharply end to end.

## Why the same question gets different answers

Even with randomness turned off, the same question can get different answers. [Thinking Machines][tml-nondeterminism-2025] found the main reason: the number of requests a server handles together varies, and the computed numbers differ slightly with it. Make the computation independent of that number, and the answer is the same every time.

[Vosti][vosti-2026], from Duke, is an inference engine for one GPU that comes with a proof of this: for a fixed model and setup, the same prompt gives the same bits however requests are batched or cached. The proof says that the answers agree, not that they are right. Vosti writes its output 1.36 to 3.19 times as fast as vLLM's batch-invariant modes, but it reads the prompt more slowly, and in an agent-like workload it is slower than the default modes of vLLM and SGLang and than SGLang's own deterministic modes.

## FPGA

[FlightLLM][flightllm-2024] runs large models on an FPGA, with 6 times the energy efficiency of a V100S GPU when handling one request at a time. [ScaleHLS][scalehls-2022] is a tool for hardware design that automatically optimises designs written in C or C++.

## Spending on compute

[Anthropic's prospectus][anthropic-prospectus-2026] for its November 2026 IPO shows what compute costs at a frontier lab. In the first nine months of 2026, revenue was $33.2 billion, and compute and infrastructure, at $18.8 billion, was the largest expense. Serving customers is the smaller part. Cost of revenue, nearly all of it compute for customer workloads, was $4.8 billion. Research and development, which covers the compute for training, research and Claude's use inside the company as well as staff, was $19.2 billion. In the third quarter, revenue grew 1,127% from a year earlier and compute spending 382%. The models run on four kinds of chips: AWS Trainium, Google TPUs, NVIDIA GPUs and AMD GPUs.

Its [IPO fact sheet][anthropic-ipo-factsheet-2026] tracks compute efficiency, defined as revenue divided by compute and infrastructure cost: it rose from 0.40x in Q1 2025 ($0.4B revenue on $0.9B compute) to 2.08x in Q2 2026 ($11.6B on $5.6B), before dipping to 1.72x in Q3 2026 ($17.0B on $9.9B, pulled down by $5.0B of more expensive short-term compute commitments). By October 2026, run-rate revenue reached about $81 billion, and total compute commitments stood at roughly $900 billion, about $451.6 billion of it expected before the end of 2030. In September 2026, over 90% of contributions to Anthropic's codebase were written by Claude.

A [December 2026 roundtable by Shixiang Tech][shixiang-2026-roundtable] makes the bear case on the model business itself: customers switch to whichever model is strongest with little loyalty, OpenAI and Anthropic together added roughly $30 billion in ARR per quarter in Q2 and Q3 while cutting prices five or six times since July, and the cost structure looks more like manufacturing than software, with marginal compute cost per call and a model shelf life of about six months.

{% include refs.md %}
