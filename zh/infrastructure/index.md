---
layout: topic
area: infrastructure
title: 基础设施
---

这一页讲怎么让模型跑得更快、更省，涵盖推理服务、底层算子、定制硬件、实验室技术栈和算力开支。更专门的主题见[加速器基准](accelerator-benchmarks/)、[Agent 写 kernel](agents-writing-kernels/) 和[形式化验证](../formal-verification/)。

## 推理服务 {#serving}

[Orca][orca-2022] 提出迭代级调度（连续批处理），每个解码步都允许已完成的请求退出、新请求加入，不用等整批跑完。模型每写一个词，都要用到前面算过的结果。这些结果存在 KV 缓存里，很占显存。[vLLM][vllm-2023] 像操作系统管内存那样分页管理它，几乎不浪费，吞吐提升 2 到 4 倍。[SGLang][sglang-2024] 让不同请求重复使用同一份缓存，适合 [agent](../agents/) 这种反复调用模型的程序。[DistServe][distserve-2024] 把读输入和写输出分到不同的 GPU，免得互相拖慢。[Mooncake][mooncake-2024] 为 Kimi 搭起以 KV 缓存为核心的 PD 分离架构，用集群空闲的 CPU、内存和 SSD 做分布式 KV 缓存池，真实负载下请求承载量提高 75%。针对稀疏 MoE 模型，[MegaScale-Infer][megascale-infer-2025] 进一步把每一层的注意力和专家 FFN 拆开部署，用乒乓微批流水隐藏通信开销。

## 加速计算 {#faster-computation}

[FlashAttention][flashattention-2022] 少在 GPU 的慢内存和快内存之间搬数据，注意力的结果不变，训练 GPT-2 快了 3 倍。[FlashAttention-4][flashattention4-2026] 针对 Blackwell GPU 上张量核心算力翻倍、而共享内存带宽和指数单元未同步放大的非对称扩展重构流水线，在 B200 BF16 上跑到最高 1613 TFLOPs/s（71% 利用率，最高快过 cuDNN 9.13 1.3 倍、Triton 2.7 倍），并改用嵌入 Python 的 CuTe-DSL 实现，编译比传统 C++ 模板快 20 到 30 倍。[Speculative Decoding][speculative-decoding-2023] 让小模型先猜几个词，大模型一次检查完，输出不变，快 2 到 3 倍。[AWQ][awq-2024] 压缩权重：它发现只要保护好最重要的 1%，误差就会小很多。

推理引擎把模型的一次前向计算拆成约一百个小 kernel，GPU 在 kernel 之间会空等。[Megakernel][megakernel-2025] 把整次前向合成一个 kernel。在 H100 上让 Llama-1B 生成单条序列时，[vLLM 和 SGLang](#serving) 最多只用到 50% 的显存带宽，megakernel 用到 78%，快 1.5 倍以上。

## 实验室的技术栈 {#lab-stacks}

几家前沿实验室在软件栈和硬件路线上已经明显分叉。

- **SpaceX / xAI** 早期用[自研的 Kubernetes、Rust 和 JAX 栈][xai-grok-2023]训练 Grok，选 Rust 是为了小团队下保证基础设施稳定。2026 年 12 月，Elon Musk 称团队放弃了在他看来扩展不到约 4.5 万张 GPU 的旧 JAX 栈，改用面向 22 万张 NVIDIA GB300 的自研 C/C++ 栈（他估计训练一个 3.6T 模型从六个多月缩到约 20 天），把风格概括为[“不是面向对象，就是 C”][musk-just-c-2026]，并称[“各处也用了一些 Rust”][musk-c-stack-2026]（其开源编程 harness [grok-build][grok-build-2026] 就是 Rust 写的）。在同一讨论串里，SpaceXSI 工程师 Joe Doliner 认为[编程 agent](../agents/coding-agents/)改写了过去的权衡：现在写代码很便宜，配着 agent 写 C++ 比过去写 Python 更灵活，还不用付 Python 的性能代价。
- **Anthropic** 在 [AWS Trainium、Google TPU、NVIDIA GPU 和 AMD GPU 四类芯片][anthropic-prospectus-2026]上原生训练和服务 Claude，并把它们当成一个可互换的算力池来调度。它把 AWS 列为主力训练伙伴，已使用[超过 100 万颗 Trainium2][anthropic-amazon-compute-2026] 并签下最高 5 GW 新增产能，同时与 Google 和 Broadcom 签下 2027 年起上线的[多 GW 级下一代 TPU 协议][anthropic-google-broadcom-2026]。在服务端，API 流量从 2024 年初到 2026 年秋涨了约 1800 倍，团队把 [Messages API 从 Python 迁到了 Rust][anthropic-rust-api-2026]：早期只改写一部分解析代码，CPU 只省了 8% 到 10%；完整迁完后，每请求 CPU 降约 70%，中位首字延迟降约 20%。Claude 用约一周写出初版核心路径，但靠线上影子流量验证行为一致花了数月。
- **OpenAI** 为了研究迭代速度[统一采用 PyTorch][openai-pytorch-2020]，并开发了 [Triton][openai-triton-2021] 让研究员不用写 CUDA 也能写出高效的 GPU kernel。它的开发工具链则明显转向 Rust，包括 [Codex CLI][codex-cli-2026] 和[收购 Astral][openai-astral-2026]（uv、Ruff、ty 的团队）。

## 为什么同一个问题答案会变 {#nondeterminism}

把随机性关掉，同一个问题还是会得到不同的回答。[Thinking Machines][tml-nondeterminism-2025] 找到的主要原因是，[服务器](#serving)每次一起处理的请求数量不一样，算出来的数会有细小差别。让计算不受这个数量影响，回答就能每次都一样。

单 GPU 推理引擎 [Vosti][vosti-2026] [证明](../formal-verification/)了自己能做到这一点。它证明的是答案一致，不是答案正确。这个保证可能要牺牲速度：在模拟 agent 的负载上，它比 vLLM 和 SGLang 的默认模式慢。

## FPGA {#fpga}

[FlightLLM][flightllm-2024] 把大模型放到 FPGA 上跑，每次处理一个请求时，能效是 V100S 显卡的 6 倍。[ScaleHLS][scalehls-2022] 是做硬件设计的工具，能自动优化用 C/C++ 写的设计。

## 算力花多少钱 {#compute-spending}

在 Anthropic，算力是最大的开支，而且花在研发上的钱比服务客户多。2026 年前九个月，它[收入 332 亿美元][anthropic-prospectus-2026]，算力和基础设施花了 188 亿美元。营业成本 48 亿美元，几乎全是跑客户请求的算力；研发 192 亿美元，包括员工和[公司内部用 Claude](../agents/working-with-agents/) 的费用。

收入涨得比算力开支快：按[它自己的数字][anthropic-ipo-factsheet-2026]，每花 1 美元算力，2025 年初带来 0.40 美元收入，2026 年三季度是 1.72 美元，不过低于二季度的 2.08 美元。

[拾象科技的闭门讨论][shixiang-2026-roundtable]仍然认为这门生意不好做：客户随时换到最强的模型，一个模型的保质期只有约 6 个月，成本结构更像制造业而不是软件。

{% include refs.md %}
