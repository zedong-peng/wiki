---
layout: topic
area: agents
title: Agents
---

An agent is a model that uses tools and works through a task step by step. The basic pattern comes from [ReAct][react-2022]: think, act, look at the result, think again.

## Coding agents

[SWE-bench][swebench-2024] collects 2,294 real GitHub issues from 12 Python projects for a model to fix; when it came out, the best model fixed 1.96% of them. [Terminal-Bench][terminal-bench-2026] tests work on the command line. Version 2.0 has 89 tasks, and frontier models scored below 65% when it was released.

The score depends not only on the model but also on the code around it, the harness, which decides what the model sees and which tools it has. [Codex CLI][codex-cli-2026] is OpenAI's. [pi][pi-coding-agent-2025] is minimal: it leaves out sub-agents and plan mode, and you add what you need. In [DeepSeek Harness][deepseek-harness-2026] every part is a plugin.

[George Hotz][geohot-ai-is-smarter-than-me-2026] says Gemini Neon was the first AI to beat him at writing GPU kernels ([figure](ai-is-smarter-than-me/) · [follow-up][geohot-get-in-losers-2026]).

## Self-improvement

AI can also improve the harness: on TerminalBench-2, versions written by AI beat the best human designs. At the scale of a whole lab, METR judges that Anthropic now improves its models on well-specified tasks about twice as fast as from March 2024 to October 2025. See [Self-improvement](self-improvement/).

## Formal verification

What a model will do cannot be proved, but parts of the harness can, and agents have become good at writing proofs. See [Formal verification](../formal-verification/).

## Working with agents

On Anthropic's most-used internal platform, about 43,000 agents were running at once in October 2026, and 72% of agents worked in teams of ten or more. See [Working with agents](working-with-agents/).

## Context and memory

Long tasks do not fit in the context window, and an agent has to remember what was said long ago. Some systems organise it first and store the result; others keep the original text and search it when needed. Which is better is still argued. See [Context and memory](memory/).

## Other

For a model's general ability, there is the [Artificial Analysis index][artificial-analysis-evals-2026], which combines nine tests into one score, and [HLE][hle-2025], 2,500 hard questions written by experts in many subjects. [AA-Omniscience][aa-omniscience-2025] tests factual recall and hallucination across 6,000 questions, rewarding right answers, penalising wrong ones and giving zero for abstaining. [FrontierPhysics][frontierphysics-2026] tests end-to-end physics research across 56 tasks from 42 physicists; across 26 model setups, none passed more than 46 of 168 rollouts.

[Pluribus][pluribus-2019] is not a language model. It learned six-player poker by playing against five copies of itself, and beat elite professionals.

{% include refs.md %}
