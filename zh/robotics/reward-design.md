---
layout: concept
areas: [robotics]
title: 奖励设计
---

机器人策略靠奖励学习，写出好的奖励要反复试错。Anthropic 的 [BIRD][bird-2026] 把让语言模型编写、修改奖励的方法放进同一套代码、用同样的预算比较：多数方法打平，几个简单选择组合起来胜过所有方法，而高分常常来自不自然的动作（[笔记](../bird/)）。Agent 也用类似的办法[改进自己的代码](../../agents/self-improvement/)。

{% include refs.md %}
