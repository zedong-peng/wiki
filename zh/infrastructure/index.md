---
layout: topic
area: infrastructure
title: 基础设施
---

这一页讲怎么让模型跑得更快、更省。

## 推理服务

模型每写一个词，都要用到前面算过的结果。这些结果存在 KV 缓存里，很占显存。[vLLM][vllm-2023] 像操作系统管内存那样分页管理它，几乎不浪费，吞吐提升 2 到 4 倍。[SGLang][sglang-2024] 让不同请求重复使用同一份缓存，适合 agent 这种反复调用模型的程序。[DistServe][distserve-2024] 把读输入和写输出分到不同的 GPU，免得互相拖慢。

## 加速计算

[FlashAttention][flashattention-2022] 少在 GPU 的慢内存和快内存之间搬数据，注意力的结果不变，训练 GPT-2 快了 3 倍。[Speculative Decoding][speculative-decoding-2023] 让小模型先猜几个词，大模型一次检查完，输出不变，快 2 到 3 倍。[AWQ][awq-2024] 压缩权重：它发现只要保护好最重要的 1%，误差就会小很多。

推理引擎把模型的一次前向计算拆成约一百个小 kernel，GPU 在 kernel 之间会空等。[Megakernel][megakernel-2025] 把整次前向合成一个 kernel。在 H100 上让 Llama-1B 生成单条序列时，vLLM 和 SGLang 最多只用到 50% 的显存带宽，megakernel 用到 78%，快 1.5 倍以上。

## 基准

[InferenceX][inferencex-2025] 是 SemiAnalysis 做的，2025 年 10 月以 InferenceMAX 的名字上线。它把同样的模型放进 SGLang、vLLM、TensorRT-LLM 等推理框架，在约二十种加速卡上跑，从 NVIDIA H100 到 Google TPU7x、Amazon Trainium3，并且随着软件更新一直测下去。每个数据点都来自一次在真机上跑的公开 GitHub Actions 任务，配方、日志和产物都有链接。同一个仓库里的 [OperatorX][operatorx-2026] 一次只测一个算子，比如一个 GEMM、一层混合专家或一个注意力模块，通过 vLLM 自己的层在 NVIDIA 和 AMD GPU 上计时，形状取自真实模型。

国产加速卡基本不在这些基准里。InferenceX 用它的微基准测过华为昇腾 950PR，OperatorX 有一个单独的脚本在它上面测 GEMM，但不在常规测试里。智源和芯片厂商一起做的 [FlagPerf][flagperf-2022] 测昆仑芯、天数智芯、沐曦、昇腾等国产芯片：厂商只能改和硬件强相关的代码，比如通信和 batch size，测试代码全部开源；但它测的是单颗芯片的离线性能，不测集群，也不测推理服务。这些基准都没有像 InferenceX 测 NVIDIA 和 AMD 那样持续测国产卡上的推理服务，这个方向还空着。

## Agent 写 kernel

[KernelBench][kernelbench-2025] 让模型把 250 个 PyTorch 工作负载改写成更快的 GPU kernel。刚发布时，前沿推理模型只有不到 20% 的情况能追平 PyTorch 的速度。Meta 的 [KernelEvolve][kernelevolve-2025] 在 Triton、CuTe DSL 和更底层的语言里搜索 kernel，面向 NVIDIA、AMD GPU 和 Meta 自己的加速器，KernelBench 的 250 道题全部写出了正确的 kernel。NVlabs 的 [KDA][kda-2026]（Kernel Design Agents）把推理引擎的瓶颈变成任务，每个任务定好工作负载、基线和精度要求；多个 agent 在共享的 GPU 上并行优化，一个隔离的评审检查每个 kernel 并测出加速比。在 B300 上，它的 kernel 让推理服务每个输出 token 的耗时比 SGLang 快 1.13 到 1.42 倍，用它写的 53 个 pull request 已经合进 SGLang、FlashInfer 等项目。它总结的第一条经验：实现很便宜，定义任务和评测才珍贵。

单个 kernel 的速度会骗人。[FastKernels][fastkernels-2026] 把 kernel 放回它所在的模型里打分：单个 kernel 1.6 到 6.6 倍的加速，放到整个模型里最多只剩 1.25 倍；胜出的 kernel 组合只有 20% 能原样正确运行；Claude Code 在单个 kernel 上追平或超过 KDA，端到端得分却只有 KDA 的一半。[Atrex-Bench][atrex-bench-2026] 从生产环境的推理记录里取了 30 个算子、440 种形状，给每个算一条 roofline 上限，也就是硬件允许的最快速度。最好的模型单独做只达到上限的约 10%，看上去的通过率很大一部分来自退回 PyTorch 实现。

## 证明 kernel 是对的

测试只能试一些输入，证明管的是所有输入。哥伦比亚大学和 CertiK 的 [TensorLean][tensorlean-2026] 针对编译后的 GPU 代码（PTX），覆盖 FlashAttention-2、3、4，DeepGEMM 和 Liger Kernel 的全部 143 个 kernel，检查有没有数据竞争、会不会结束、结果是否在浮点误差允许的范围内。这些 kernel 按不同配置编译出 2078 个实例，它证明了 1180 个是对的，在其余的里面找到 66 个新 bug。MLC 社区的 [TxVerify][txverify-2026] 让 agent 给 NVIDIA Blackwell GPU 上的 13 个 kernel 写 Lean 证明：七个是小的原型，六个是生产环境用的，包括 FlashAttention-4 和 FlashMLA。过程中修掉了三个同步 bug。它的定理会写明哪些浮点运算被当作精确的，并列出需要人来审查的假设。

[TrainVerify][trainverify-2025] 高一层：检查把训练拆到多张 GPU 上的方案，算出来的和单卡模型是不是一回事，最大验证到 8192 张 GPU 上的 Llama 3 405B。它按实数推理，不考虑舍入；检查的是方案，不是执行方案的软件。

这些证明管的是对不对，不管快不快。最接近速度的是 [Pico][pico-2026]，它的分析方法在 Rocq 里证明过是可靠的，针对一个 warp（一组同步执行的线程），能给出一个 CUDA kernel 的内存事务数和 bank 冲突数的界，但这不等于运行时间。

## Zedong 的看法：拿基准来 hill climb

> 很适合用来 hill climb，给 AI 验证些 infra 的想法，比如在 InferenceX 验证 megakernel。一眼能看出来和 SGLang、vLLM 差距多大，并且卡种类也全。OperatorX 应该也有用。benchmark 找到了主流用的，或者自己搭完，就可以给 AI 自己 hill climb 了。我现在 research 完全是在找和搭 benchmark。
>
> 如果 infra 形式化验证能搞好，那确实就和证明黎曼猜想一样，RSI 就行了，感觉就是搞 100% 仿真器一样。但是有真机器跑，可能这个场景就比较玩具。也不好说，形式化证明就可以找到理论上的上界。

原文能支持的部分：InferenceX 确实把 SGLang、vLLM 等框架放在约二十种加速卡上对比，上面的 megakernel 也是拿 vLLM 和 SGLang 做的对照。形式化验证已经能用在生产环境的 kernel 上，TensorLean 和 TxVerify 就是例子，但它们各自依赖一套对 GPU 行为的形式化描述，这套描述和真实硬件一致只是假设，没有证明。这里没有工作证明一个 kernel 最快能有多快。最接近上界的是 Atrex-Bench 的 roofline 上限，它来自硬件的算力和带宽，不是证明出来的。FastKernels 提醒，只在算子上 hill climb 要小心：单个 kernel 的提升放到端到端会大幅缩水。

## 为什么同一个问题答案会变

把随机性关掉，同一个问题还是会得到不同的回答。[Thinking Machines][tml-nondeterminism-2025] 找到的主要原因是，服务器每次一起处理的请求数量不一样，算出来的数会有细小差别。让计算不受这个数量影响，回答就能每次都一样。

杜克大学的 [Vosti][vosti-2026] 是一个单 GPU 推理引擎，并且证明了这一点：模型和部署固定时，不管请求怎么拼批、怎么缓存，同样的提示词得到的结果每一位都相同。它证明的是答案一致，不是答案正确。它写输出的速度是 vLLM batch-invariant 模式的 1.36 到 3.19 倍，但读提示词更慢；在模拟 agent 的负载上，它比 vLLM 和 SGLang 的默认模式慢，也比 SGLang 自己的确定性模式慢。

## FPGA

[FlightLLM][flightllm-2024] 把大模型放到 FPGA 上跑，每次处理一个请求时，能效是 V100S 显卡的 6 倍。[ScaleHLS][scalehls-2022] 是做硬件设计的工具，能自动优化用 C/C++ 写的设计。

## 算力花多少钱

[Anthropic 2026 年 11 月 IPO 的招股书][anthropic-prospectus-2026] 给出了一家前沿实验室的算力账。2026 年前九个月，收入 332 亿美元，算力和基础设施花了 188 亿美元，是最大的一项开支。服务客户只占小头：营业成本 48 亿美元，几乎全是跑客户请求的算力；研发 192 亿美元，包括训练、研究和公司内部用 Claude 的算力，也包括员工的费用。第三季度收入同比增长 1127%，算力开支增长 382%。模型跑在四种芯片上：AWS Trainium、Google TPU、NVIDIA GPU 和 AMD GPU。

它的 [IPO Fact Sheet][anthropic-ipo-factsheet-2026] 追踪了算力效率（收入除以算力和基础设施成本）：从 2025 年一季度的 0.40 倍（4 亿美元收入、9 亿美元算力）升到 2026 年二季度的 2.08 倍（116 亿对 56 亿），三季度回落到 1.72 倍（170 亿对 99 亿，主要因为当季交付了 50 亿美元更贵的短期算力合约）。到 2026 年 10 月，年化收入约 810 亿美元；总算力承诺约 9000 亿美元，其中约 4516 亿美元预计在 2030 年底前发生。2026 年 9 月，Anthropic 代码库里超过 90% 的代码贡献由 Claude 写出。

[拾象科技 2026 年末的闭门讨论][shixiang-2026-roundtable] 从另一面看模型生意：需求侧客户跟着最强模型随时切换、几乎没有忠诚度，OpenAI 和 Anthropic 在二、三季度合计单季新增 ARR 都在 300 亿美元左右、7 月以来各自降价五六次；供给侧每次调用都有算力边际成本，一个模型的保质期往往只有 6 个月，成本结构更像制造业而不是传统软件。

{% include refs.md %}
