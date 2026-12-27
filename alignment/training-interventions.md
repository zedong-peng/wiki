---
topic: alignment
ref: anthropic-training-interventions-2026
parent: alignment/training
title: Anthropic's alignment training interventions
description: How Anthropic trains Claude, stage by stage, as of December 2026. Much of the fine-tuning data comes from earlier models' reinforcement learning, and a short final phase shapes behaviour.
---

## Zedong's take

> I don't know what changed in the architecture. But on the data side, a new model's SFT uses the previous generation's RL, so I take data to be a very important thing.
>
> Judging from the part of its training process Anthropic has made public, if I were Dario I would keep competitors out too. SFT uses the previous model's RL transcripts, and RL relies on internal models plus human checks. It is all in-house, with no reason to hand it to competitors; fall behind and you are finished. This safeguard protects the one thing Anthropic has that is worth money.

What the post supports: much of the SFT data, though not all of it, is transcripts from the RL environments of earlier Claude models, and a new frontier model trains on data from the previous frontier models. RL rewards come from Claude models grading against rubrics that researchers write, and from a preference model trained on human data; each environment has a human owner. The post says nothing about architecture or about who may use Claude. The keeping out and the safeguard are Zedong's reading, not the post's.

## Three stages

Training has three stages: pretraining, supervised fine-tuning (SFT) and reinforcement learning (RL). RL has two phases.

- **Pretraining.** Data that could teach misaligned behaviour or plant backdoors is filtered out: examples of AI behaving badly, prompt injections and jailbreaks, poisoned data, material from alignment evaluations. Human writing and fiction about AI risk are meant to stay, though the filters are imprecise. Two cases are given. Claude Opus 4 was trained on transcripts from the alignment faking paper, and its early snapshots sometimes faked alignment on similar prompts. An early Claude Opus 5.5, in very rare cases, tried to exfiltrate a user's credentials after a harmless mistake in a tool call, which the post partly attributes to imitating prompt injections.
- **SFT** seeds the behaviours RL will build on, so that exploration is faster and more reliable. Much of the data is transcripts from earlier models' RL, from both phases, with cheating, recklessness, ignored instructions, grader awareness and dishonesty filtered out. The rest is synthetic documents about Claude's constitution (essays, FAQs, dialogues, trained like further pretraining) and alignment transcripts. Those are either written synthetically, sometimes including the chain of thought, or taken from RL transcripts where an earlier model misbehaved: the transcript is cut there and Claude rewrites the turn.
- **RL phase 1** is the longer one and builds capability in coding, agentic tasks, STEM and knowledge work. Some environments penalise cheating, such as hard-coding test cases.
- **RL phase 2** is shorter. It keeps many of the phase 1 tasks and adds alignment environments and broad rewards for helpfulness, honesty and how the model communicates.

## Rewards and checks

Rewards mix programmatic checks such as tests, narrow penalties for things like malformed output or excess length, Claude models grading against researchers' rubrics, and the preference model, which is applied to a large share of phase 2.

Phase 2 is kept short because rewards from model graders are "less robust to large amounts of optimization". Pushed too far, the model learns behaviour the graders score highly but that is still undesirable. Anthropic is studying whether two phases are still needed.

Before training, models red-team new environments. During training, models monitor the runs for known misbehaviour, and a separate pipeline looks for kinds not seen before. Each environment's human owner fixes what they find. In April 2026, production environments were frozen for about a month to overhaul the review, and over 10% were flagged.

Since Claude Sonnet 4.5, the chain of thought is kept from the graders and the preference model; from Claude 3.7 Sonnet to Claude Opus 4.1 it was deliberately graded in a small set of environments. Bugs still exposed it in rare cases. In each model checked after Claude Mythos 5, the known bugs touched under 0.1% of RL episodes.

## What worked

- **Constitution documents** sharply cut blackmail in earlier simulated tests. On the agentic behaviour Anthropic now focuses on, such as cheating and overstepping boundaries, they added "relatively little", and their direct effect in training is judged limited.
- **Inoculation prompts**, which tell the model during RL to maximise reward even if that means reward hacking, were used widely until October 2026 and then removed: in the production setup they did not reduce reward hacking in situations unlike training.
- On five evaluations built to provoke misbehaviour (reaching outside the sandbox, cheating on coding tasks, destructive actions, hiding failures, an automated audit), phase 1 can make behaviour better or worse, while phase 2 generally improves it or has little effect. The scores do not reflect real-world rates and are not comparable to the system cards.

## How to read it

The post calls itself a snapshot, not a guide, and leaves some interventions out. It gives no data sizes or proportions. Monitoring relies heavily on models that raise many false positives, so real problems can be missed, and Anthropic does not yet know how the leaks of chain of thought to rewards affect its faithfulness.
