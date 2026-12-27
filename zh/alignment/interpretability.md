---
layout: concept
areas: [alignment]
title: 看模型内部
---

[Refusal Direction][refusal-direction-2024] 在 13 个开源聊天模型里发现，拒绝回答由内部的一个方向控制。去掉它，模型就不再拒绝有害请求；加上它，无害的也会拒绝。可见现在的安全训练很容易被绕开。

[Persona Vectors][persona-vectors-2025] 找到了“邪恶”“讨好”“编造”这些性格对应的方向，可以用来监控模型、防止它在训练中变坏，也能提前找出有问题的训练数据。

{% include refs.md %}
