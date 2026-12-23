---
layout: topic
area: agents
title: "Agent"
description: "让语言模型动手做事：方法、编码 agent、操作屏幕和玩游戏，以及记忆。"
---

Agent 就是放在循环里的语言模型：做一个动作，看结果，再决定下一步。

它只能看到上下文里的内容，以前的对话要先存下来，用的时候再取。各个记忆系统的区别在于先对历史做多少加工：有的抽取事实、建图，有的保留原文直接检索。最后一节是支持简单做法的证据。

会自我改进的 agent 在[测试时学习](../test-time-learning/)，通用的 agent 测试在[评测](../evaluation/)。
