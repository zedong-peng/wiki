---
layout: concept
areas: [agents]
title: Context and memory
---

## Context

Long tasks do not fit in the context window. [Recursive Language Models][rlm-2026] keep the long text outside and let the model search it with code. [Context Language Models][context-lm-2026] let the model decide what to keep and what to delete. NVIDIA's [You don't need long context][no-long-context-2026] notes that later tokens can cost up to 7× more to generate on frontier open-weight models, and shows that frequent compaction keeps accuracy intact across long-horizon tasks—even with at most one action per context on software-engineering tasks.

## Memory

There are two ways to remember what was said long ago, usually tested on [LoCoMo][locomo-2024] and [LongMemEval][longmemeval-2025]:

- **Organise first, then store.** [Mem0][mem0-2025] keeps key points, [Zep][zep-2025] a knowledge graph with times, and [Hindsight][hindsight-2025] facts, experiences and beliefs separately.
- **Keep the original and search it.** [HippoRAG][hipporag-2024] searches through a graph (with [HippoRAG 2][hipporag2-2025] adding deeper passage integration so it beats standard RAG on factual as well as associative tasks); [zg][zvec-grep-2026] lets the agent search by keyword or meaning.

Recent evidence favours keeping the original, at least with strong models. It [scored 15.9 points higher][fidelity-before-structure-2026] on LoCoMo when only the storage changed. In [a small test][memorytax-2026] with Claude Opus 5.5, searching the original was the most accurate, at less than half the cost of reading everything. Claude Code [works this way too][cherny-lesse-interview-2026], with text files and no vector database ([notes](../cherny-lesse-interview/)). For material that changes little, such as legal work, [Anthropic suggests][anthropic-context-engineering-2025] that a mix of searching and fetching beforehand may suit better.

[Anthropic][anthropic-agent-memory-2026] treats agent memory as notes saved across sessions and frames writing a memory as predicting what a future session will need, using offline "dreaming" to replay logs, fix mistakes and promote notes up the hierarchy. [RAG in a Trenchcoat][rag-in-a-trenchcoat-2026] finds that a minimal RAG baseline (BRIDGE, using 17–154× fewer tokens than full context) matches SOTA on recall benchmarks, but retrieval alone does not guarantee compliance: lifting standing rules to the top of context raises rule application from 52.6% to 94.7% without changing storage or retrieval.

Putting what was learned into the weights instead is [continual learning](../../post-train/continual-learning/).

{% include refs.md %}
