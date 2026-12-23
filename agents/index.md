---
layout: topic
area: agents
title: Agents
---

An agent is a model that uses tools and works through a task step by step. The basic pattern comes from [ReAct][react-2022]: think, act, look at the result, think again.

## Coding agents

[SWE-bench][swebench-2024] collects 2,294 real GitHub issues from 12 Python projects for a model to fix; when it came out, the best model fixed 1.96% of them. [Terminal-Bench][terminal-bench-2026] tests work on the command line. Version 2.0 has 89 tasks, and frontier models scored below 65% when it was released.

The score depends not only on the model but also on the code around it, the harness, which decides what the model sees and which tools it has. [Codex CLI][codex-cli-2026] is OpenAI's. [pi][pi-coding-agent-2025] is minimal: it leaves out sub-agents and plan mode, and you add what you need.

## Self-improvement

AI can also improve the harness. [Meta-Harness][meta-harness] has an agent read the code, scores and logs of every earlier version and write a new one; on TerminalBench-2 the results beat the best human designs. [Darwin Gödel Machine][darwin-godel-machine-2025] changes its own code and keeps many versions to build on, going from 20% to 50% on SWE-bench. [Live-SWE-agent][live-swe-agent-2025] needs no training beforehand and writes its own tools while it fixes a bug ([notes](live-swe-agent/)).

[GEPA][gepa-2025] changes only the prompt: the model reads its own logs and draws lessons from them. Over six tasks it beats reinforcement learning by 6% on average, with as few as one thirty-fifth of the attempts.

## Context

Long tasks do not fit in the context window. [Recursive Language Models][rlm-2026] keep the long text outside and let the model search it with code and call itself on parts of it, so the input can be up to a hundred times longer than the window. [Context Language Models][context-lm-2026] treat the context as a file, and the model decides what to keep and what to delete.

## Memory

How does an agent remember what was said long ago? The usual tests are [LoCoMo][locomo-2024] and [LongMemEval][longmemeval-2025]: a very long chat history, and questions about its details.

There are two approaches. One organises first and stores the result: [Mem0][mem0-2025] extracts the key points of a conversation, [Zep][zep-2025] builds a knowledge graph with times, and [Hindsight][hindsight-2025] stores facts, experiences and beliefs separately. The other keeps the original text and searches it when needed: [HippoRAG][hipporag-2024] retrieves through a graph, and [zg][zvec-grep-2026] lets the agent search by keyword or by meaning.

Which is better is still argued. [Fidelity Before Structure][fidelity-before-structure-2026] changed only what is stored, and the original text scored 15.9 points higher on LoCoMo. [MemoryTax][memorytax-2026] found on one LoCoMo conversation that Mem0 beats reading the full history only with GPT-4o-mini; with Claude Opus 5.5, an agent that searches the original text itself is the most accurate, for less than half of what reading everything costs.

## Other

For a model's general ability, there is the [Artificial Analysis index][artificial-analysis-evals-2026], which combines nine tests into one score, and [HLE][hle-2025], 2,500 hard questions written by experts in many subjects.

[Pluribus][pluribus-2019] is not a language model. It learned six-player poker by playing against five copies of itself, and beat elite professionals.

{% include refs.md %}
