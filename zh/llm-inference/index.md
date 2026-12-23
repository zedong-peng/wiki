---
layout: topic
area: llm-inference
title: LLM 推理
description: 让训练好的模型跑得更快、更便宜。
---

回答分两个阶段。Prefill 一次读完整个提示，主要受算力限制；decode 一个一个地写 token，主要受内存带宽限制。这里的工作要么加速其中一个阶段，要么让两者不互相拖慢。
