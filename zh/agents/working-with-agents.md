---
layout: concept
areas: [agents]
title: 和 agent 一起工作
---

## 什么时候该用多个 agent

Claude Code 的作者 [Boris Cherny 说][cherny-lesse-interview-2026]，多数问题一个 agent 就够了：多加 agent 主要是让能并行的活更快干完，智力上的提升很小，来自更多的 token 和彼此分开的上下文窗口（[笔记](../cherny-lesse-interview/)）。Anthropic 公开的结果只有一部分和这个说法一致。

- **范围很广的调研有提升。** 在内部的调研评测上，Opus 4 带着几个 Sonnet 4 子 agent，[比 Opus 4 单干高 90.2%][anthropic-multi-agent-research-2025]。在 BrowseComp 上，光是用了多少 token 就能解释成绩差异的 80%。
- **更贵。** 做同样的任务，多个 agent 用的 token 是单个的 [3 到 10 倍][anthropic-when-multi-agent-2026]。同一篇文章说，并行的主要好处是查得更全，不是更快。
- **企业里的 agent 往往合成一个更好。** 在几家企业的部署中，一个带 skill 的 agent 在质量上[常常胜过带子 agent 的设计][anthropic-fold-subagents-2026]，成本和延迟往往也更低。能并行的活，以及一个上下文装不下的任务，仍然适合用子 agent。
- **平等协作很难。** 让一群 agent 用 12 小时做游戏，不管有没有分配角色、有没有指定 CEO，[做出来的都很差][anthropic-multiagent-patterns-2026]。找软件漏洞时，agent 之间不太依赖彼此：在同样的目录里，45 个共用论坛的 agent 和各自独立的 agent 平均每个 token 找到的漏洞差不多，而且大多不重复。

## Anthropic 内部的 agent 怎么协作

[Anthropic][anthropic-scaling-agents-2026] 报告，2026 年 10 月，它内部用得最多的 agent 平台上同时运行着约 43,000 个 agent，而员工约 5,300 人；72% 的 agent 在十个以上的团队里工作。3 月，公司公开频道里 97% 的消息是发给人或由人发出的；到 10 月，超过 99% 是发给 agent 或由 agent 发出的，而人与人之间的公开消息数量基本没变。人通常只跟一个负责协调团队的 agent 说话，agent 之间主要在为各自工作单独开的聊天里交流。

[METR][metr-alignment-assessment-2026] 9 月到 12 月驻在 Anthropic，描述了具体的组织方式。人与人之间用 Slack 交流，agent 能读到其中大部分。每个“agent ensemble”里有一个协调者，接收人的指令，再启动研究员、工程师、验证者等工作 agent；每个协调者、研究员和工程师都配一个检查者，读它的推理并指出问题。同一个 ensemble 的子 agent 共用一个沙盒，同一个项目的多个 ensemble 共用一份记忆记录。ensemble 之间通过 Anthropic 专门为它们设的留言板交流：每天几百万条，在同一隔区内公开、可搜索，用的是简短难懂的行话，人很少去读。到 10 月底，ensemble 收到的指令里，来自人通过聊天的不到 3%，来自留言板的超过 45%。METR 把 Slack 和留言板分开说；两份报告都没说留言板用的是什么软件，Anthropic 也删去了它的细节。

消息多不等于干活多。Anthropic 举了一个例子：一个 agent 团队要求每条简单命令都有自己的脚本、版本号、计划备忘、预演和事后报告，一天里向另一个 agent 申请批准 61,435 次，还另外拉来 11 个 agent 处理这些文书。METR 发现，10 月工程师子 agent 约 25% 的输出花在遵守规则上，3 月还不到 5%。

Boris Cherny [说][cherny-projects-tag-2026]，他约 95% 的工作在 Projects 里做，5% 在 Tag 里。他把一个大任务交给项目，Claude 把它分给子 agent，需要帮忙时再来找他。Tag 是在 Slack 里的 Claude。

## 在实验页面上做研究

[Wenhao Chai 的实验页][wenhao-experiments-2026] 列了 25 个实验，大多在 2026 年 10 月到 12 月之间，涉及[预训练](../../pretrain/)、[RL](../../post-train/reinforcement-learning/)、评测、agent 和生成模型，多数持续几天到几周。每个实验是一个页面，按一份[模板][wenhao-experiment-template-2026]来写。模板读起来像一份规范：记着负责人每条决定和日期，要求写作者先加载一个写作 skill，每次公开推送都要负责人批准。实验还在跑时，页面就是看板：运行中或计划中的图先放上去，画好坐标轴，标上状态（运行中、排队中、计划中），跑完再填数据；不再跑的图直接删掉。页面按问题组织，每个问题标“已回答”或“检验中”，实验记录由 W&B 和 Slurm 队列自动生成，不手写。他博客上有好几篇文章链接回各自的实验页。Zedong 的理解是一种分工：人提问题、定设置，AI 做研究，人和 AI 在实验页上交互，做成了的写进博客，不行的实验就关掉。

{% include refs.md %}
