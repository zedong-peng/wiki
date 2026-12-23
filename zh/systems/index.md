---
layout: topic
area: systems
title: "系统与硬件"
description: "训练好的模型怎么跑得快、跑得便宜，以及底下的硬件。"
---

模型回答分两个阶段。Prefill 一次读完整个提示，主要受算力限制；decode 一个一个地写 token，主要受内存带宽限制。这里的工作大多是加速其中一个阶段，或者让两者不互相拖慢。
