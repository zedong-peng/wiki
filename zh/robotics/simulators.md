---
layout: concept
areas: [robotics]
title: 仿真器
---

训练都在仿真里进行，也就是在电脑里同时模拟几千个一样的机器人。[全身动作](../whole-body-motion/)里不少工作都用 [MuJoCo][mujoco-2012]，它是一个物理引擎，负责计算物体怎么动、怎么碰撞。[mjlab][mjlab-2026] 是训练机器人的工具包，用 MuJoCo 的 GPU 版，一条命令就能装好，SuperMimic 和 CanonMimic 都用它训练。[Isaac Lab][isaac-lab-2025] 是英伟达做的同类工具包，还能渲染逼真的画面，SONIC 用它训练。[NablaEngine][nablaengine-2026] 的物理计算和 MuJoCo 一致，还能算出梯度，也就是动作稍微改一点、后面会变多少，∇PO 就靠它来改进策略。

{% include refs.md %}
