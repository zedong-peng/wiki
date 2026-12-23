---
layout: topic
area: hardware
title: "Hardware and chip design"
description: "Running models on FPGAs, and using models and compilers to design hardware."
---

The first half is about running language models on FPGAs. An FPGA has far less memory bandwidth than a data-centre GPU, so these designs try to use what there is more fully: dataflow built for the model, low-precision arithmetic, and data laid out to suit the memory. Reported speeds use different models, precisions and boards, so they cannot be compared directly.

The second half is about designing hardware. High-level synthesis (HLS) turns C-like code into a circuit. A full run of the tools can take hours, and the result depends on many settings. The works predict the outcome, search the settings, offer better languages to write in, or have a language model write the code.
