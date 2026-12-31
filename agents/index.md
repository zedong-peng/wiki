---
layout: topic
area: agents
title: Agents
---

An agent is a model that uses tools and works through a task step by step. The basic pattern comes from [ReAct][react-2022]: think, act, look at the result, think again. [Pluribus][pluribus-2019] is not a language model—it learned six-player poker by playing against five copies of itself, and beat elite professionals.

In practice, software work is where agents have moved fastest: [coding agents](coding-agents/) pair models with harnesses that decide what the model sees and which tools it can call, while [formal verification](../formal-verification/) is used both to prove parts of those harnesses correct and as a target for agents writing proofs. Beyond single tasks, agents are increasingly used for [self-improvement](self-improvement/)—rewriting their own harnesses and accelerating AI research—and organised into teams alongside people, covered under [working with agents](working-with-agents/). How they hold long tasks and remember past sessions outside model weights is under [context and memory](memory/).

## General ability {#general-ability}

For a model's general ability, there is the [Artificial Analysis index][artificial-analysis-evals-2026], which combines nine tests into one score, and [HLE][hle-2025], 2,500 hard questions written by experts in many subjects. [AA-Omniscience][aa-omniscience-2025] tests factual recall and hallucination across 6,000 questions, rewarding right answers, penalising wrong ones and giving zero for abstaining. [FrontierPhysics][frontierphysics-2026] tests end-to-end physics research across 56 tasks from 42 physicists; across 26 model setups, none passed more than 46 of 168 rollouts.

{% include refs.md %}
