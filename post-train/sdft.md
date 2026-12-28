---
topic: post-train
ref: sdft-2026
parent: post-train/continual-learning
title: Self-Distillation Enables Continual Learning (SDFT)
description: Teaches a model from examples by letting the same model, shown the example, act as its own teacher. It learns new tasks better than ordinary fine-tuning and forgets less.
---

Ordinary fine-tuning (SFT) makes a model copy an expert's answer, which is often unlike anything it would write, and this damages its other abilities. In SDFT the model learns from its own writing instead. It plays two roles: the student answers the question, and the teacher, the same model with an expert example in its prompt, scores every token. No reward is needed.

- **It learns better.** On new facts, 89% of answers had every detail right, against 80% for SFT.
- **It forgets less.** Trained on three skills in turn, it kept the earlier ones; SFT lost each when the next began.
- **It suits larger models.** On science questions it was worse than SFT at 3B and better at 7B and 14B, because the teacher must be able to learn from an example in its prompt.

It costs about 2.5 times the compute of SFT and struggles with large changes in behaviour. A [later comparison](../when-cl-requires-learning/) tests a different variant under the same name.
