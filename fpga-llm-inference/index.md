---
layout: topic
area: fpga-llm-inference
title: FPGA LLM inference
description: Running language models on reconfigurable hardware.
---

An FPGA has far less memory bandwidth than a data-centre GPU, so these designs try to use what there is more fully: dataflow built for the model, low-precision arithmetic, and data laid out to suit the memory.

Reported speeds use different models, precisions and boards, so they cannot be compared directly.
