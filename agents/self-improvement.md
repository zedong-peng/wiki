---
layout: concept
areas: [agents]
title: Self-improvement
---

AI can improve the [harness](../coding-agents/), the code around a model, and speed up the research behind the next model.

## Improving the harness

[Meta-Harness][meta-harness] has an agent read the code, scores and logs of every earlier version and write a new one; on TerminalBench-2 the results beat the best human designs. [Darwin Gödel Machine][darwin-godel-machine-2025] changes its own code and keeps many versions to build on, going from 20% to 50% on SWE-bench. [Live-SWE-agent][live-swe-agent-2025] needs no training beforehand and writes its own tools while it fixes a bug ([notes](../live-swe-agent/)).

[GEPA][gepa-2025] changes only the prompt: the model reads its own logs and draws lessons from them. Over six tasks it beats [reinforcement learning](../../post-train/reinforcement-learning/) by 6% on average, with as few as one thirty-fifth of the attempts.

The same loop is used on [GPU kernels](../../infrastructure/agents-writing-kernels/) and [robot rewards](../../robotics/reward-design/).

## AI speeding up AI research

The same question at the scale of a whole lab: is AI making AI research faster? Measuring it needs a scale that outlasts any one benchmark, since benchmarks saturate within months. The [Epoch Capabilities Index][eci-2025] stitches dozens of benchmarks together and puts every model on one scale, with Claude 3.5 Sonnet at 130 and GPT-5 at 150. Anthropic and OpenAI each keep a version that adds their internal benchmarks.

From August to October 2026, [METR][metr-ai-rd-acceleration-2026] worked with Anthropic's internal data. On Anthropic's version of the index, the benchmark scores of its models have grown 1.9 times as fast since October 2025 as before (95% interval 1.5 to 2.8): about two years of the earlier progress in one. METR's overall judgment is that Anthropic is improving its models on well-specified tasks about twice as fast as from March 2024 to October 2025, perhaps 80% of the speed-up because of AI. AI cannot yet make highly significant contributions to the most important parts of training on its own.

[OpenAI's report][openai-research-acceleration-2026] shows the same from inside. From March to October 2026, its agents' success without human help on research tasks that take a person 2 to 4 hours rose from 23% to 46%. The gain is jagged: 79% for monitoring training runs, 25% for writing inference and serving code. On OpenAI's version of the index, its best model rose about 9 points in 2025 and another 22 in 2026.

[METR's time horizon][metr-time-horizon-2026] is the length of task, in human working time, that a model finishes half the time. It doubles about every 3.6 months. Claude Opus 5.5 and GPT-6 Astra are at about 39 and 40 hours, with wide intervals (12 to 1,253 hours for Opus 5.5) because the tasks are running out; METR has added a new suite of longer ones.

OpenAI's chief scientist, [Jakub Pachocki][perplexity-intelligence-2026], proposes another yardstick: perplexity, how well a model predicts held-out text, which tracks [pretraining](../../pretrain/scale/). On OpenAI's internal code, GPT-3.5 was at a log-perplexity of about 0.99, GPT-4 at about 0.91, and OpenAI's models are now below 0.8. He proposes that labs agree on limits, by perplexity and other measures, that they will not cross until their ability to understand and monitor AI behaviour reaches a concrete milestone, such as a successor to chain-of-thought monitors.

The investor [Elad Gil][gil-ai-10x-2027] predicts, without new measurements, that 2027 will be a 10X year. His reasons: capabilities grow on an exponential while understanding and adoption spread linearly, so the labs are about six months ahead of the rest of Bay Area AI, which is six months ahead of the rest of tech, which is a year or more ahead of everyone else; work is moving from one agent to swarms of agents, such as OpenAI's roughly 10,000 agents in parallel on Navier–Stokes; and a weak form of recursive self-improvement, each model doing more of the work of building the next, is already here. His 10X is not tied to any measure; METR's measurement above is a factor of about two.

{% include refs.md %}
