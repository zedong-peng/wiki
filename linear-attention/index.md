---
layout: topic
area: linear-attention
title: Linear attention
description: Sequence models whose cost per token does not grow with length.
---

Ordinary attention looks back at every earlier token, so its cost and its cache grow with the text. The models here compress the past into a state of fixed size. Exact details can get lost that way, which is one reason some models keep a few ordinary attention layers.
