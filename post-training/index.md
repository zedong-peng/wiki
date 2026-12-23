---
layout: topic
area: post-training
title: "Post-training and continual learning"
description: "How a model changes after pretraining, and how it can keep learning once it is deployed."
---

A pretrained model can be trained with rewards, taught by a stronger model, or corrected in plain language. One question runs through these works: does reinforcement learning teach a model something new, or bring out what pretraining already put there? The third section holds evidence for both.

A model is normally frozen once it ships, and whatever it picks up in a conversation is gone when the context ends. The later sections try to change that, and mostly differ in where the new learning is kept: in weights that last, in weights that are reset after each input, or outside the model in notes, tools and code. No approach wins everywhere. In [the one comparison here that runs all three kinds under the same protocol](when-cl-requires-learning/), which method did best depended on what had changed in the world.

Titles in bold have a page here. The others link to the original. Agents that improve their own tools and code are in [Agents](../agents/), and training on written principles is in [Alignment and interpretability](../alignment/).
