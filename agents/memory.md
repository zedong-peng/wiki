---
layout: concept
areas: [agents]
title: Context and memory
---

## Context

Long tasks do not fit in the context window. [Recursive Language Models][rlm-2026] keep the long text outside and let the model search it with code. [Context Language Models][context-lm-2026] let the model decide what to keep and what to delete.

## Memory

There are two ways to remember what was said long ago, usually tested on [LoCoMo][locomo-2024] and [LongMemEval][longmemeval-2025]:

- **Organise first, then store.** [Mem0][mem0-2025] keeps key points, [Zep][zep-2025] a knowledge graph with times, and [Hindsight][hindsight-2025] facts, experiences and beliefs separately.
- **Keep the original and search it.** [HippoRAG][hipporag-2024] searches through a graph; [zg][zvec-grep-2026] lets the agent search by keyword or meaning.

Recent evidence favours keeping the original, at least with strong models. It [scored 15.9 points higher][fidelity-before-structure-2026] on LoCoMo when only the storage changed. In [a small test][memorytax-2026] with Claude Opus 5.5, searching the original was the most accurate, at less than half the cost of reading everything. Claude Code [works this way too][cherny-lesse-interview-2026], with text files and no vector database ([notes](../cherny-lesse-interview/)). For material that changes little, such as legal work, [Anthropic suggests][anthropic-context-engineering-2025] that a mix of searching and fetching beforehand may suit better.

Putting what was learned into the weights instead is [continual learning](../../post-train/continual-learning/).

{% include refs.md %}
