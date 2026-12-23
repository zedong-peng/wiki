---
layout: topic
area: diffusion
title: "Diffusion and flow models"
description: "Models that generate a whole sample in a few steps instead of writing left to right."
---

Most of the works here are language models. They usually start from a sequence of masks and fill it in over several passes. Fewer passes make it faster, but positions filled in the same pass cannot see each other's answers, so quality can drop. Much of the work on decoding is about this trade-off. Flow matching goes from noise to data along a continuous path, and some of the newer models do it in one step.
