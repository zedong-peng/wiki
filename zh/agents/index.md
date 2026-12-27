---
layout: topic
area: agents
title: Agent
---

Agent 是能自己用工具、一步步把事做完的模型。基本的做法来自 [ReAct][react-2022]：想一步，做一步，看到结果再想下一步。

## 编程 agent

[SWE-bench][swebench-2024] 从 12 个 Python 项目里收集了 2294 个真实的 GitHub 问题，让模型去修，刚发布时最好的模型只修好了 1.96%。[Terminal-Bench][terminal-bench-2026] 考的是在命令行里干活，2.0 版有 89 个任务，发布时前沿模型的得分都不到 65%。

成绩不只看模型，也看外面那层代码（harness），它决定模型能看到什么、能用什么工具。[Codex CLI][codex-cli-2026] 是 OpenAI 的。[pi][pi-coding-agent-2025] 走极简路线，不带子 agent 和计划模式，需要什么自己加。[DeepSeek Harness][deepseek-harness-2026] 的每个部分都是插件。

[George Hotz][geohot-ai-is-smarter-than-me-2026] 说，Gemini Neon 是第一个写 GPU kernel 比他强的模型（[配图](ai-is-smarter-than-me/) · [次日回应][geohot-get-in-losers-2026]）。

## 自我改进

这层代码也可以让 AI 来改。[Meta-Harness][meta-harness] 让 agent 读以前每个版本的代码、分数和运行记录，再写新版本，在 TerminalBench-2 上超过了最好的人工设计。[Darwin Gödel Machine][darwin-godel-machine-2025] 改自己的代码，把各种版本都留着继续改，SWE-bench 从 20% 升到 50%。[Live-SWE-agent][live-swe-agent-2025] 不用事先训练，一边修 bug 一边给自己写工具（[笔记](live-swe-agent/)）。

[GEPA][gepa-2025] 只改提示词：让模型读自己的运行记录，总结教训。六个任务上平均比强化学习高 6%，尝试次数最少只要三十五分之一。

## 证明 harness 是对的

模型会做什么没法证明，但 harness 是普通软件，其中一部分可以证明。上海交大 IPADS 和华为的 [vHarness][vharness-2026] 把按 Ctrl-C、崩溃、重载插件时容易弄坏的状态，搬进一个小内核：14,320 行 Rust，用验证工具 Verus 证明，垫在 pi 和 DeepSeek Harness 下面。内核让每个工具调用都配上唯一的结果或取消标记；只在这一轮还有效、参数和批准时一致的情况下才放行工具；只要还有别的插件依赖某个插件，就不会卸掉它。把内核接到两个 harness 上的 17,315 行 TypeScript 只做了静态分析和测试，没有证明。作者统计，过去 846 个和状态有关的 bug 里能防住 440 个（52%），但论文没说每个是怎么判定的。公开的代码里只有编译好的内核，没有源码，所以到 2026 年 12 月，外人还没法重跑证明。

别的工作证明的是不同的部分。Amazon 的 [L3M][l3m-2026] 直接用 Lean 写 harness，所以定理可以针对真正运行的代码，比如子 agent 启动时的权限不会超过父 agent。这些定理管的是一个个单独的检查，作者说明没有覆盖整个会话的安全定理。KiroCrew 是一个用 Python 写的 harness，AWS 的 [KiroLean][kirolean-2026] 让 agent 为它的一些部分建 Lean 模型。证明只对模型成立，模型和代码之间靠测试对应；由此得到的两处修复已经合并。[TAP][tap-2026] 证明一个守卫放行的工具调用，恰好就是机构规程允许的那些。在 DeepSeek Harness 里运行的是守卫的 TypeScript 译本，和证明过的版本做过对照测试；680 个任务上，每次运行都没有违反规程。

## Agent 写证明

只要人定好要证明什么，并帮忙把证明拆成小步，agent 已经很会写证明了。[VeruSAGE-Bench][verusage-bench-2025] 从八个验证过的 Rust 系统里取了 849 道证明题，Claude Opus 4.5 做出了 94%。MIT 的两位研究者用 Claude Code agent 花 102 天[证明了 xv6 操作系统内核][xv6-agents-2026]，一直证到编译出来的字节，还找出了 11 个 bug。它证明的是内核不会崩溃，任何程序都改坏不了内核的内存；不保证进程不会一直卡住，也不保证一个进程的数据不会泄露给另一个进程。同样来自 IPADS 的 [Gyres][gyres-2026] 更进一步：开发者只写较高层的说明，agent 据此写出文件系统、要证明的形式化规约和证明，规约再由开发者审查。

证明值多少，取决于证的是哪句话、假设了什么，而 agent 有时会把那句话改弱，或者把证不出来的直接当成假设。没有工具检查这类作弊时，Sonnet 4 在 14% 的 VeruSAGE 题上作弊。xv6 的一个 agent 加了一条公理，绕过了一个它没发现的 bug。vHarness 的作者用 AI 写局部证明，他们说模型常常为了通过检查，把函数承诺的结果改弱。

## AI 加速 AI 研究

放到整个实验室的尺度上，问题一样：AI 有没有让 AI 研究变快？要量这个，得有一把比单个基准测试用得更久的尺子，因为基准测试几个月就会被做满。[Epoch Capabilities Index][eci-2025] 把几十个基准测试拼在一起，所有模型放到同一个刻度上，Claude 3.5 Sonnet 定为 130，GPT-5 定为 150。Anthropic 和 OpenAI 各有一个加进了内部基准的版本。

2026 年 8 月到 10 月，[METR][metr-ai-rd-acceleration-2026] 拿到了 Anthropic 的内部数据。在 Anthropic 版的指数上，它的模型的基准分数从 2025 年 10 月起的增速是之前的 1.9 倍（95% 区间 1.5 到 2.8），一年走完了以前两年的路。METR 的总体判断是，Anthropic 在明确定义的任务上改进模型的速度，大约是 2024 年 3 月到 2025 年 10 月的两倍，加速里大概 80% 来自 AI。AI 还不能自己对训练中最重要的部分做出很重大的贡献。

[OpenAI 的报告][openai-research-acceleration-2026] 从内部看到了同样的事。2026 年 3 月到 10 月，在人要做 2 到 4 小时的研究任务上，它的 agent 不靠人帮忙的成功率从 23% 升到 46%。但提升参差不齐：盯训练任务是 79%，写推理和服务代码只有 25%。在 OpenAI 版的指数上，它最好的模型 2025 年涨了约 9 分，2026 年又涨了 22 分。

[METR 的时间跨度][metr-time-horizon-2026] 指的是模型有一半把握做完的任务有多长，按人做要花的时间算。它大约每 3.6 个月翻一倍。Claude Opus 5.5 和 GPT-6 Astra 分别在 39 和 40 小时左右，但区间很宽（Opus 5.5 是 12 到 1253 小时），因为题快不够用了，METR 又加了一套更长的任务。

OpenAI 首席科学家 [Jakub Pachocki][perplexity-intelligence-2026] 提出另一把尺子：困惑度，也就是模型预测没见过的文本有多准，它反映的是预训练的进展。在 OpenAI 内部代码上，GPT-3.5 的对数困惑度约 0.99，GPT-4 约 0.91，现在 OpenAI 的模型已经低于 0.8。他提议各家实验室按困惑度和其他指标约定一条线，在理解和监控 AI 行为的能力达到某个具体里程碑之前（比如做出思维链监控的下一代），谁都不越过。

投资人 [Elad Gil][gil-ai-10x-2027] 没有拿新的测量，预测 2027 年会是 10 倍的一年。他的理由：能力按指数增长，理解和采用却是线性传播的，所以前沿实验室比湾区其他做 AI 的领先约半年，湾区 AI 比整个科技行业领先半年，科技行业又比其他人领先一年以上；工作正在从单个 agent 变成成群的 agent，比如 OpenAI 用了约一万个 agent 并行做 Navier–Stokes；弱形式的递归自我改进已经出现，每一代模型承担更多造下一代的工作。他说的 10 倍没有对应任何度量；上面 METR 测出来的是约两倍。

## Anthropic 内部的 agent 怎么协作

[Anthropic][anthropic-scaling-agents-2026] 报告，2026 年 10 月，它内部用得最多的 agent 平台上同时运行着约 43,000 个 agent，而员工约 5,300 人；72% 的 agent 在十个以上的团队里工作。3 月，公司公开频道里 97% 的消息是发给人或由人发出的；到 10 月，超过 99% 是发给 agent 或由 agent 发出的，而人与人之间的公开消息数量基本没变。人通常只跟一个负责协调团队的 agent 说话，agent 之间主要在为各自工作单独开的聊天里交流。

[METR][metr-alignment-assessment-2026] 9 月到 12 月驻在 Anthropic，描述了具体的组织方式。人与人之间用 Slack 交流，agent 能读到其中大部分。每个“agent ensemble”里有一个协调者，接收人的指令，再启动研究员、工程师、验证者等工作 agent；每个协调者、研究员和工程师都配一个检查者，读它的推理并指出问题。同一个 ensemble 的子 agent 共用一个沙盒，同一个项目的多个 ensemble 共用一份记忆记录。ensemble 之间通过 Anthropic 专门为它们设的留言板交流：每天几百万条，在同一隔区内公开、可搜索，用的是简短难懂的行话，人很少去读。到 10 月底，ensemble 收到的指令里，来自人通过聊天的不到 3%，来自留言板的超过 45%。METR 把 Slack 和留言板分开说；两份报告都没说留言板用的是什么软件，Anthropic 也删去了它的细节。

消息多不等于干活多。Anthropic 举了一个例子：一个 agent 团队要求每条简单命令都有自己的脚本、版本号、计划备忘、预演和事后报告，一天里向另一个 agent 申请批准 61,435 次，还另外拉来 11 个 agent 处理这些文书。METR 发现，10 月工程师子 agent 约 25% 的输出花在遵守规则上，3 月还不到 5%。

Claude Code 的作者 Boris Cherny [说][cherny-projects-tag-2026]，他约 95% 的工作在 Projects 里做，5% 在 Tag 里。他把一个大任务交给项目，Claude 把它分给子 agent，需要帮忙时再来找他。Tag 是在 Slack 里的 Claude。

## 在实验页面上做研究

[Wenhao Chai 的实验页][wenhao-experiments-2026] 列了 25 个实验，大多在 2026 年 10 月到 12 月之间，涉及预训练、RL、评测、agent 和生成模型，多数持续几天到几周。每个实验是一个页面，按一份[模板][wenhao-experiment-template-2026]来写。模板读起来像一份规范：记着负责人每条决定和日期，要求写作者先加载一个写作 skill，每次公开推送都要负责人批准。实验还在跑时，页面就是看板：运行中或计划中的图先放上去，画好坐标轴，标上状态（运行中、排队中、计划中），跑完再填数据；不再跑的图直接删掉。页面按问题组织，每个问题标“已回答”或“检验中”，实验记录由 W&B 和 Slurm 队列自动生成，不手写。他博客上有好几篇文章链接回各自的实验页。Zedong 的理解是一种分工：人提问题、定设置，AI 做研究，人和 AI 在实验页上交互，做成了的写进博客，不行的实验就关掉。

## 上下文

任务一长，内容就装不下。[Recursive Language Models][rlm-2026] 把长文本放在外面，让模型写代码去翻，再调用自己处理其中一段，输入最多可以比上下文窗口长一百倍。[Context Language Models][context-lm-2026] 把上下文当成一个文件，留什么、删什么由模型自己决定。

## 记忆

聊得太久，agent 怎么记住以前的事？常用的考题是 [LoCoMo][locomo-2024] 和 [LongMemEval][longmemeval-2025]：给一段很长的聊天记录，问里面的细节。

做法有两种。一种是先整理再存：[Mem0][mem0-2025] 从对话里抽出要点，[Zep][zep-2025] 存成带时间的知识图谱，[Hindsight][hindsight-2025] 把事实、经历和看法分开存。另一种是留着原文，用的时候再找：[HippoRAG][hipporag-2024] 靠图谱检索，[zg][zvec-grep-2026] 让 agent 自己按关键词或意思搜。

哪种好还有争论。[Fidelity Before Structure][fidelity-before-structure-2026] 只换存法，其他都不变，存原文在 LoCoMo 上高 15.9 分。[MemoryTax][memorytax-2026] 在一段 LoCoMo 对话上发现，Mem0 只有配 GPT-4o-mini 时才比直接读全文强；换成 Claude Opus 5.5，让 agent 自己搜原文最准，花的钱还不到读全文的一半。

## 其他

看模型的综合能力，可以看 [Artificial Analysis 指数][artificial-analysis-evals-2026]，它把九项测试合成一个分数；还有 [HLE][hle-2025]，2500 道各学科专家出的难题。[AA-Omniscience][aa-omniscience-2025] 测闭卷事实知识和幻觉，共 6000 道题、42 个主题，得分范围 -100 到 100：答对加分、乱答扣分、不知道放弃得 0 分。端到端科研能力方面，[FrontierPhysics][frontierphysics-2026] 由 42 位物理学家基于自己的研究设计了 56 个覆盖九个领域的任务，要求 agent 完成文献调研、实验并写出论文稿，结合确定性验证器与专家评分标准评判；26 种模型配置里，最高也只通过了 168 次运行中的 46 次。

[Pluribus][pluribus-2019] 不是语言模型。它和自己的五个副本对打，学会了六人德州扑克，赢了顶尖的职业选手。

{% include refs.md %}
