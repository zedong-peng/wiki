---
layout: concept
areas: [robotics]
title: 全身动作
---

人形机器人还要控制整个身体，常用的办法是[模仿人的动作](../motion-data/)。[BeyondMimic][beyondmimic-2025] 用同一套设置学会了侧翻、旋踢和冲刺。[SONIC][sonic-2025] 说明数据和算力越多，动作越好，但它用 128 张 GPU 训练了一周。

新方法便宜得多：

- [SuperMimic][supermimic-2026] 在学出来的[世界模型](../world-models/)里练习，一张 GPU 训练 3 小时，失败的动作就比 SONIC 少。
- [MimicNow][mimicnow-2026] 还会挑出仍然失败的动作专门练，一张 GPU 只要 15 分钟。
- [∇PO][nablapo-2026] 直接从[仿真器](../simulators/)算出该怎么改，在一个小测试上，约 5 分钟就达到 SuperMimic 3 小时的得分。

这三个的成绩都来自仿真，只用了一种机器人，测的也是训练时用过的动作，所以看不出遇到新动作会怎样。

一个策略通常只能用在训练时的那种机器人上。[CanonMimic][canonmimic-2026] 同时在很多种机器人上训练，在仿真里换到 16 种没见过的人形机器人，能跟上 94% 的新动作。

{% include refs.md %}
