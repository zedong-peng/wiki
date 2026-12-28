---
topic: agents
ref: live-swe-agent-2025
parent: agents/self-improvement
title: Live-SWE-agent
description: 一个写代码的 agent，开始时只有命令行，修 bug 的过程中自己写工具。强模型用了会变好，弱模型可能差很多。
---

Live-SWE-agent 开始时只有命令行，修 bug 的过程中自己把工具写成脚本。不需要训练：提示里告诉它可以写工具，每走一步再提醒它想想，现在写一个有没有帮助。

- **强模型会变好。** 在 SWE-bench Verified 上，比不写工具的同一个 agent 高 3 到 5 个点，成本差不多；Claude 4.5 Sonnet 从 70.6% 升到 75.4%。
- **主要靠每步提醒。** 在 50 道题上，不写工具是 62%，只在开头提一句是 64%，加上每步提醒是 76%。
- **弱模型可能变差。** 同样这些题，GPT-5-Nano 从 44% 掉到 14%，经常陷入循环。

一道题做完工具就扔了，所以它不会跨题学习。
