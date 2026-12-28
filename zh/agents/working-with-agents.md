---
layout: concept
areas: [agents]
title: 和 agent 一起工作
---

## 什么时候该用多个 agent

先用一个 agent。多加 agent 主要是[让能并行的活更快干完][cherny-lesse-interview-2026]（[笔记](../cherny-lesse-interview/)），用的 token 却是 [3 到 10 倍][anthropic-when-multi-agent-2026]。

- **值得：** 范围很广、能拆成互不依赖的几块的调研。在 Anthropic 的内部评测上，主 agent 带子 agent [比单个 agent 高 90.2%][anthropic-multi-agent-research-2025]。
- **往往不值得：** 企业里的 agent。一个带 skill 的 agent 在质量上[常常胜过带子 agent 的设计][anthropic-fold-subagents-2026]。
- **还没解决：** 一群 agent 平等协作做一个东西。让它们做游戏，不管有没有分配角色，[做出来的都很差][anthropic-multiagent-patterns-2026]。

## Anthropic 内部的 agent 怎么协作

到 2026 年 10 月，[Anthropic][anthropic-scaling-agents-2026] 的主要内部平台上，平均每个员工对应约八个同时运行的 agent，多数在十个以上的团队里工作。[METR][metr-alignment-assessment-2026] 那年秋天驻在那里，描述了一个团队怎么组织：

- **一个协调者**接收人的指令，再启动干活的 agent。人通常只跟它说话。
- **检查者**配给每个协调者、研究员和工程师，读它们的推理，指出问题。
- **共用的记忆和留言板**把各个团队连起来。留言板人很少去读。

消息多不等于干活多。有个团队要求每条简单命令都有计划备忘、预演和报告，一天里向另一个 agent 申请批准 61,435 次。

Claude Code 的作者 Boris Cherny [主要用 Projects 工作][cherny-projects-tag-2026]：他交一个大任务，Claude 分给子 agent，需要帮忙时再来找他。

## 在实验页面上做研究

[Wenhao Chai][wenhao-experiments-2026] 给每个实验一个页面，按[模板][wenhao-experiment-template-2026]来写：写明问题和负责人的决定，计划中的图一开始就放上去，跑完再填；实验记录自动生成，不手写。Zedong 的理解是一种分工：人提问题、定设置，AI 做研究，人和 AI 在实验页上交互，做成了的写进博客，不行的实验就关掉。

{% include refs.md %}
