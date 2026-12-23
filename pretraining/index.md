---
layout: topic
area: pretraining
title: "Pretraining and architectures"
description: "What a model is built from, and the first stage of training it: learning from a very large amount of text."
---

In pretraining a model learns to predict the next token of a very large body of text. The first three sections ask how large the model and the data should be, what to train on, and how this stage affects the reinforcement learning that follows.

Most language models are Transformers, and the next three sections replace or change some of the parts. Ordinary attention looks back at every earlier token, so its cost and its cache grow with the text. Linear attention and state space models compress the past into a state of fixed size. Exact details can get lost that way, which is one reason some models keep a few ordinary attention layers.

Diffusion language models do not write from left to right. They usually start from a sequence of masks and fill it in over several passes. Fewer passes make it faster, but positions filled in the same pass cannot see each other's answers, so quality can drop.

What comes after pretraining is in [Post-training and continual learning](../post-training/).
