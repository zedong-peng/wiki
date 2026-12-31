---
layout: concept
areas: [agents]
title: Self-improvement
---

AI can improve the [harness](../coding-agents/), the code around a model, and speed up the research behind the next model.

## Improving the harness

[Meta-Harness][meta-harness] has an agent read the code, scores and logs of every earlier version and write a new one; on TerminalBench-2 the results beat the best human designs. [Darwin Gödel Machine][darwin-godel-machine-2025] changes its own code and keeps many versions to build on, going from 20% to 50% on SWE-bench. [Live-SWE-agent][live-swe-agent-2025] needs no training beforehand and writes its own tools while it fixes a bug ([notes](../live-swe-agent/)).

[GEPA][gepa-2025] changes only the prompt: the model reads its own logs and draws lessons from them. Over six tasks it beats [reinforcement learning](../../post-train/#reinforcement-learning) by 6% on average, with as few as one thirty-fifth of the attempts.

[autoresearch][karpathy-autoresearch-2026], by Andrej Karpathy, applies the same loop to pretraining research on one GPU: the person edits a markdown spec (`program.md`), and the agent modifies a simplified `nanochat` training script, trains for five minutes, keeps or discards the change, and repeats overnight.

The same loop is used on [GPU kernels](../../infrastructure/agents-writing-kernels/) and [robot rewards](../../robotics/#reward-design).

## AI speeding up AI research

By METR's measurement, Anthropic now improves its models on well-specified tasks about twice as fast as before, mostly because of AI. AI cannot yet do the most important parts of training on its own.

- **Measured from outside.** [METR][metr-ai-rd-acceleration-2026] studied Anthropic's internal data in autumn 2026. It puts progress at about twice the rate before October 2025, with perhaps 80% of the speed-up due to AI.
- **Measured from inside.** [OpenAI][openai-research-acceleration-2026] says its agents' success on research tasks of 2 to 4 hours doubled in seven months, to 46%. They are good at watching training runs and weak at writing inference code.

Benchmarks fill up within months, so the choice of scale matters:

- The [Epoch Capabilities Index][eci-2025] joins dozens of benchmarks into one scale.
- [METR's time horizon][metr-time-horizon-2026] is the length of task a model finishes half the time. It doubles about every 3.6 months, but is now very uncertain because the tasks are running out.
- [Perplexity][perplexity-intelligence-2026], how well a model predicts unseen text, is the proposal of OpenAI's Jakub Pachocki, who wants labs to agree on limits based partly on it.

The investor [Elad Gil][gil-ai-10x-2027] predicts a "10X year" in 2027, without a measurement behind the number.

{% include refs.md %}
