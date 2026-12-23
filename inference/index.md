---
layout: topic
area: inference
title: "Inference and systems"
description: "Making a trained model answer faster and cheaper."
---

Answering has two phases. Prefill reads the whole prompt at once and is mostly limited by compute. Decode writes one token at a time and is mostly limited by memory bandwidth. The works here speed up one of the two, or keep them from slowing each other down.
