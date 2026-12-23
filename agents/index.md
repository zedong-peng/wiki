---
layout: topic
area: agents
title: "Agents"
description: "Language models that act: writing code, using a screen, remembering, searching, doing research. Programs that play poker are here too."
---

An agent is a language model in a loop: it takes an action, reads the result and decides what to do next.

It only sees what is in its context, so anything else has to be stored and fetched. Memory systems differ in how much they process the history first: some extract facts or build graphs, others keep the original text and search it. Retrieval does the same for documents: find the passages that matter, then answer from them.

The last two sections are about games with hidden information, mostly no-limit Texas hold'em. The other player's cards cannot be seen, so a program cannot simply search ahead as in chess: the right move depends on what each side may be holding.

Titles in bold have a page here. The others link to the original. General tests of agents are in [Evaluation](../evaluation/).
