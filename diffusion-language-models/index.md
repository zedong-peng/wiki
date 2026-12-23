---
layout: topic
area: diffusion-language-models
title: Diffusion language models
description: Language models that fill in many positions at once instead of writing left to right.
---

Most of these start from a sequence of masks and fill it in over several passes. Fewer passes make it faster, but positions filled in the same pass cannot see each other's answers, so quality can drop. Much of the work on decoding is about this trade-off.
