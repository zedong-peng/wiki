---
layout: concept
areas: [agents]
title: Context and memory
---

## Context

Long tasks do not fit in the context window. [Recursive Language Models][rlm-2026] keep the long text outside and let the model search it with code and call itself on parts of it, so the input can be up to a hundred times longer than the window. [Context Language Models][context-lm-2026] treat the context as a file, and the model decides what to keep and what to delete.

## Memory

How does an agent remember what was said long ago? The usual tests are [LoCoMo][locomo-2024] and [LongMemEval][longmemeval-2025]: a very long chat history, and questions about its details.

There are two approaches. One organises first and stores the result: [Mem0][mem0-2025] extracts the key points of a conversation, [Zep][zep-2025] builds a knowledge graph with times, and [Hindsight][hindsight-2025] stores facts, experiences and beliefs separately. The other keeps the original text and searches it when needed: [HippoRAG][hipporag-2024] retrieves through a graph, and [zg][zvec-grep-2026] lets the agent search by keyword or by meaning.

Which is better is still argued. [Fidelity Before Structure][fidelity-before-structure-2026] changed only what is stored, and the original text scored 15.9 points higher on LoCoMo. [MemoryTax][memorytax-2026] found on one LoCoMo conversation that Mem0 beats reading the full history only with GPT-4o-mini; with Claude Opus 5.5, an agent that searches the original text itself is the most accurate, for less than half of what reading everything costs.

Claude Code also searches the original. It once had a vector database for finding code and dropped it, and its memory is now plain text files that the model writes and searches, [says its creator, Boris Cherny][cherny-lesse-interview-2026] ([notes](../cherny-lesse-interview/)). That is experience with code, given without numbers. [Anthropic's guide][anthropic-context-engineering-2025] says that searching at the time of need avoids a stale index, but that fetching some data beforehand is faster, and that a mix may suit material that changes little, such as legal or finance work.

Putting what was learned into the weights instead is [continual learning](../../post-train/continual-learning/).

{% include refs.md %}
