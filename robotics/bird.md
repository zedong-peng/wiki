---
topic: robotics
ref: bird-2026
parent: robotics/reward-design
title: "A Bird's-Eye View of Iterative Reward Design (BIRD)"
description: One codebase for methods that let a language model write and revise RL rewards. Compared on equal terms, most methods tie, a few simple choices beat them all, and high scores often come from unnatural behaviour.
---

Iterative reward design lets a language model write a robot's reward, train a policy on it, look at the result and revise. Many methods do this, each tested in its own setup. BIRD puts 14 of them in one codebase and compares six published ones with equal training budgets.

- **Most methods tie.** Extra rounds help less and less.
- **Simple choices win.** Most design choices made no clear difference. Changing one choice at a time and keeping what helped gave two combinations that beat every published method.
- **High scores hide bad behaviour.** On humanoid tasks, nearly every policy moved unnaturally, and scripts that hop backwards or rock in place score as well. One high-scoring policy pressed on a patient's arm with over 3 kN.

The lesson beyond robotics: do not let a score, or a model's own judgment, be the only check on automated improvement.

The naturalness ratings come from two of the authors, and one model wrote every reward.
