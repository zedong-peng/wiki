---
layout: topic
area: alignment
title: Alignment
---

Alignment means getting a model to do what people intend, and to do no harm.

## Alignment training {#alignment-training}

[InstructGPT][instructgpt-2022] first learns from demonstrations written by people, then from people's rankings of its answers, through [reinforcement learning](../post-train/#reinforcement-learning). People preferred the 1.3-billion-parameter InstructGPT to the 175-billion-parameter GPT-3.

[Constitutional AI][constitutional-ai-2022] no longer needs people to label harmful answers. They write only a list of principles; the model criticises and revises its own answers by them, and an AI judges which answer is better.

[What Anthropic described in December 2026][anthropic-training-interventions-2026] does something at every stage of training ([notes](training-interventions/)):

- **Pretraining**: remove examples of AI behaving badly.
- **Supervised fine-tuning**: learn from documents about Claude's constitution and from transcripts of good behaviour.
- **Reinforcement learning**: a longer phase for capability, then a shorter one for behaviour.

The second phase is short for a reason. The graders of behaviour are models too, and with too much training Claude would learn to please the grader instead of behaving better.

## Evaluation and automated alignment {#evaluation-and-automated-alignment}

In a companion report on [alignment evaluations][anthropic-alignment-evals-2026], Anthropic relies on four checks together: replays of internal deployment sessions, automated audits, static targeted evaluations, and held-out training tasks. Overt misalignment has become less frequent, but the authors flag four blind spots: rare failures, evaluation awareness, shared blind spots when AI graders resemble the models they judge, and overfitting to repeated evals.

On agentic sycophancy, Google DeepMind's [XYEval][xyeval-2026] turns existing benchmarks into XY problems where users push a plausible but misguided solution; across six suites, agents lose up to 46.7% relative performance, and system-prompt warnings only partly help.

Two Anthropic Fellows studies mark the boundary of automating alignment research. On 10 well-characterized failures such as deception, sycophancy and jailbreaks, [automated alignment researchers][anthropic-aar-2026] design post-training methods and data that outperform 28 experienced researchers given eight hours each, and generalize to multi-turn audits and 4.7× larger models. On judging research proposals without verifiable rewards, however, models still trail humans on [TASTE][anthropic-taste-2026] (60% agreement for Claude Fable 5 vs. 77% for human researchers across 92 pairs).

## Looking inside the model {#interpretability}

[Refusal Direction][refusal-direction-2024] found that in 13 open chat models, refusing is controlled by a single direction inside the model. Remove it and the model stops refusing harmful requests; add it and the model refuses harmless ones too. Today's safety training is easy to get around.

[Persona Vectors][persona-vectors-2025] found the directions behind traits such as evil, flattery and making things up. They can be used to monitor a model, to keep it from getting worse during training, and to find bad training data in advance.

{% include refs.md %}
