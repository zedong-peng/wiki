---
layout: topic
area: architectures
title: "Architectures"
description: "What a model is built from: linear attention, state spaces, residual connections."
---

Most language models are Transformers. The works here replace or change some of the parts.

Most of them are about attention. Ordinary attention looks back at every earlier token, so its cost and its cache grow with the text. Linear attention and state space models compress the past into a state of fixed size. Exact details can get lost that way, which is one reason some models keep a few ordinary attention layers.
