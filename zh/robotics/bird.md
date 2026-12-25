---
topic: robotics
ref: bird-2026
title: "A Bird's-Eye View of Iterative Reward Design（BIRD）"
description: Anthropic 把让语言模型编写、修改强化学习奖励函数的已发表方法放进同一套代码。条件对齐后，多数方法打平，多数设计选择没有帮助，只有少数简单的选择有用。基准分数高，也不代表机器人做出了想要的行为。
---

## 问题

强化学习（RL）里，策略（控制机器人的网络）通过最大化奖励函数来学习。要写出既容易优化、又能让机器人做出预期行为的奖励，通常需要专家反复试错。**迭代式奖励设计（iterative reward design，IRD）**用语言模型自动完成这个循环：提出奖励代码，用它训练策略，评估策略，修改奖励，再重复。Eureka 和 Text2Reward 开创了这条路线，后来的许多方法又加上了树搜索、进化种群、验证器和新的反馈形式。

这些方法很难比较，因为它们的实现、背后的模型、能用的反馈和测试环境都不一样。BIRD（Benchmark for Iterative Reward Design）来自 Anthropic Fellows Program 和 Anthropic，把它们放到同一套条件下。

## BIRD 怎么做

作者把 IRD 循环拆成五个阶段：生成奖励、验证奖励、训练策略、评估奖励、选择奖励。每个已发表的方法都写成一份简短的 YAML 配置，记录它在每个阶段的选择。两个方法做了同样的选择，就共用同一段代码，这样实现上的差异不会变成干扰因素。BIRD 用这种方式表示了 14 个 IRD 方法。

方法之间还能看到的东西也不同。**有监督**方法可以用环境的基准分数给候选奖励排序。**无监督**方法永远看不到基准分数；比如 RDA 让视觉语言模型根据策略运行过程中截取的画面，给任务完成度打分。

实验用了四组环境：MuJoCo、Meta-World MT10、Assistax 和 HumanoidBench，策略训练预算对齐。所有奖励都由 Claude Opus 5 编写；RDA 和作者自己的配方也用它做视觉语言评审。

## 发现

**1. 多数已发表方法表现差不多。** 作者比较了 6 个已发表方法。REvolve 在各组环境中最强，只在 HumanoidBench 上落后于 RDA。除此之外，原文说"no other method consistently outperforms any other with non-overlapping CIs, suggesting these methods are surprisingly similar performance-wise"（没有别的方法能稳定地超过另一个且置信区间不重叠，说明这些方法的表现惊人地相似）。RDA 是比较中唯一的无监督方法，在 Assistax 和 HumanoidBench 上更不稳定，因为只看视频很难判断任务是否成功。增加迭代轮数的收益递减，可能是因为后面几轮主要在调整写成加权和的奖励的系数。

**2. 多数设计选择没有稳定的帮助。** 作者在多个基线和任务上消融了 30 个设计选择。原文说"most choices do not consistently improve performance over the baseline, including many of our own proposals"（多数选择没有稳定地超过基线，包括作者自己提出的许多选择）。只有四个明显有帮助：保留在候选奖励自身下回报最高的策略检查点、以摘要形式给出反馈、用任务成功率作为候选的适应度、保留四轮历史。结论是"additional algorithmic complexity does not reliably improve IRD"（额外的算法复杂度并不能可靠地改进 IRD）。

**3. 少数简单选择组合起来，超过了已发表方法。** 作者从 RDA 出发，在四个 Meta-World 任务上每次改一个选择做爬山搜索，试了 24 个配置后停止。结果是 **ERA-U**：在 RDA 上加了五个选择，包括 RF-Agent 的 design thought、保留自身奖励最高的检查点、以及除非被超过否则保留当前最优。**ERA-S** 只比 ERA-U 改了一处：候选奖励改按参考奖励排序，而不按视觉语言模型的完成度评分。在汇总的 Bradley–Terry 排名里，ERA-S 和 ERA-U 排第一、第二。ERA-S 超过了最强的有监督基线 REvolve，ERA-U 超过了它的起点 RDA，置信区间都不重叠。去掉开发时用过的任务，排名不变。作者说这两个配方是为了说明简单选择加小规模搜索就能走很远，不是推荐直接采用的方法；他们认为继续搜索会大幅超过它们。

**4. 分数更高，不等于做出了想要的行为。** 两位作者给策略的运行录像打分，一项是完成度（任务做到了吗），一项是自然度（是按预期的方式做到的吗）。所有方法，包括 ERA-U 和 ERA-S，在 Assistax 和 HumanoidBench 上都没有做到稳定的成功和自然。

- HumanoidBench 上，73 个自然度评分里有 70 个是 0，而且全部是高置信度给出的。IRD 策略在行走和爬行任务上动作狂乱；67 个学出来的策略里，9 个超过参考奖励 75% 的全部被评为不自然。手写的脚本策略朝后跳、原地摇摆，也能拿到相近的奖励。
- Assistax 的挠痒任务上，一个策略在参考奖励上得分很高，但一度对病人手臂施加超过 3 kN 的力。
- 人类的完成度评分在 Meta-World 上和基准分数密切相关（ρ = 0.78），在 Assistax（0.36）和 HumanoidBench（0.26）上关系很弱。两位评分者在完成度上的一致性（ρ = 0.83）高于自然度（ρ = 0.54）。
- 视觉语言评审（Opus 5）在低分策略上和人类评分者相当，但在高分策略上，它与基准分数的偏差几乎翻倍，到约 0.42。原文说它"least reliable where it matters most: telling a good policy from a very good one"（在最要紧的地方最不可靠：区分好策略和很好的策略）。它还给一些摄像机视角看不到任务结果的片段打了分。

## 讨论

作者总结了"两条小小的苦涩教训"：语言模型搜索能超过人写的奖励，而对奖励设计流程本身的设计做搜索也有成效，所以经验性搜索应该占更大比重。但搜索更好，前提是目标能表达我们想要的东西。作者推测，除非把自然度写进目标或反馈，更强的 IRD 方法"will widen rather than close the gap between score and naturalness"（会扩大而不是缩小分数和自然度之间的差距）。他们也提醒，不要把基于模型的反馈当作自主改进的唯一监督。

## 局限

- 人类评分来自两位作者，不一定代表更广泛的偏好。
- 只评估了一部分 IRD 方法，LIMEN、Auto-MC 这类专门方法没有纳入。
- 没有研究计算效率。
- ERA-U 和 ERA-S 来自一次刻意做小的搜索。
- 没有更换生成奖励的模型和评审模型，基准信息也可能已经进入模型。
- 评估全部在机器人控制任务上。

## 来源

- 论文：[arXiv:2610.04364](https://arxiv.org/abs/2610.04364)，2026 年 10 月 3 日，30 页。
- 代码：[safety-research/bird](https://github.com/safety-research/bird)。
