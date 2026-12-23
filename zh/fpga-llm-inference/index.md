---
layout: topic
area: fpga-llm-inference
title: FPGA 上的 LLM 推理
description: 在可重构硬件上跑大语言模型。
---

FPGA 的内存带宽远低于数据中心 GPU，所以这些设计都在想办法把带宽用满：为模型定制数据流，用低精度运算，按内存的特点摆放数据。

各篇报告的速度用的模型、精度和板卡都不一样，不能直接比。
