---
topic: post-train
ref: sdft-2026
parent: post-train/continual-learning
title: Self-Distillation Enables Continual Learning (SDFT)
description: Teaches a model from examples by letting the same model, shown the example, act as its own teacher. It learns new tasks better than ordinary fine-tuning and forgets less.
---

## Background

The usual way to teach a model from examples is supervised fine-tuning (SFT): train it to reproduce the expert's answer. That answer is often unlike anything the model would write, and pulling it there damages other abilities. Reinforcement learning trains on the model's own outputs and forgets less, but it needs a reward, which many tasks do not have.

## How it works

One model plays two roles:

- The **student** sees only the question and writes an answer.
- The **teacher** is the same model with an expert example in its prompt. It scores every token the student wrote.

Training moves the student toward the teacher. The student therefore learns from the example while training on its own writing. In a tool-use test, seeing an example raised the model from 42% to 100%, and its outputs stayed closer to the original model than those of an SFT-trained one (KL divergence 0.68 against 1.26).

The teacher is a moving average of the student. The theory calls for reverse KL as the loss, but the authors found forward KL worked best in practice.

## Results

New facts from 2025 Wikipedia articles, on Qwen2.5-7B-Instruct. Accuracy (%):

| | All details correct | No wrong statement | Indirect questions |
|---|---|---|---|
| SFT | 80 | 95 | 80 |
| SDFT | 89 | 100 | 98 |
| The right article in the prompt | 91 | 100 | 100 |

- **Several skills in a row.** Trained on tool use, science and medicine in turn, SDFT kept the earlier skills. SFT lost each one when the next began.
- **Reasoning models.** Given examples with answers but no reasoning, SFT took Olmo-3-7B-Think from 31.2% to 23.5% on medical questions. SDFT took it to 43.7%.
- **Bigger models gain more.** Against SFT on science questions, SDFT was 3.3 points worse at 3B, 4.0 better at 7B and 6.9 better at 14B.

## Limits

- It is only as good as the model's ability to learn from an example in its prompt, which is why small models do not benefit.
- It costs about 2.5 times the compute of SFT and 4 times the training time.
- It struggles with large changes in behaviour, such as making a non-reasoning model reason.
- Some forgetting remains.

[A Berkeley comparison](../when-cl-requires-learning/) reports that SDFT damages stable facts when others are updated. That study used its own variant, whose teacher is the model from the previous stage and not one shown an example, so the result may not carry over to the method described here.
