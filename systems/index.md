---
layout: topic
area: systems
title: "Systems and hardware"
description: "How a trained model runs fast and cheaply, and the hardware under it."
---

A model answers in two phases. Prefill reads the whole prompt at once and is mostly limited by compute. Decode writes one token at a time and is mostly limited by memory bandwidth. Most of the works here speed up one of the two, or keep them from slowing each other down.
