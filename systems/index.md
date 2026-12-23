---
layout: topic
area: systems
title: "Systems and hardware"
description: "Making a trained model run faster and cheaper, and designing the hardware it runs on."
---

A model answers in two phases. Prefill reads the whole prompt at once and is mostly limited by compute. Decode writes one token at a time and is mostly limited by memory bandwidth. The first four sections speed up one of the two, or keep them from slowing each other down.

An FPGA has far less memory bandwidth than a data-centre GPU, so designs for it try to use what there is more fully: dataflow built for the model, low-precision arithmetic, and data laid out to suit the memory. Reported speeds use different models, precisions and boards, so they cannot be compared directly.

The last two sections are about designing hardware. High-level synthesis (HLS) turns C-like code into a circuit. A full run of the tools can take hours, and the result depends on many settings.
