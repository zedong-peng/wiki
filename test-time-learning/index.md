---
layout: topic
area: test-time-learning
title: "Test-time learning"
description: "How a model can keep learning after it is deployed."
---

A language model is normally frozen once it ships. Whatever it picks up in a conversation is gone when the context ends. The work here tries to change that, and mostly differs in where the new learning is kept: in weights that last, in weights that are reset after each input, or outside the model in notes, tools and code.

No approach wins everywhere. In [the one comparison here that runs all three kinds under the same protocol](when-cl-requires-learning/), which method did best depended on what had changed in the world.

Titles in bold have a page here. The others link to the original.
