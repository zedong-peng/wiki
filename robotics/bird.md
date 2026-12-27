---
topic: robotics
ref: bird-2026
parent: robotics/reward-design
title: "A Bird's-Eye View of Iterative Reward Design (BIRD)"
description: One codebase for methods that let a language model write and revise RL rewards. Compared on equal terms, most methods tie, a few simple choices beat them all, and high scores often come from unnatural behaviour.
---

## Background

A robot policy learns by maximising a reward, and writing a reward that is easy to learn from and still asks for the right behaviour takes trial and error. Iterative reward design (IRD) hands this loop to a language model: write reward code, train a policy on it, evaluate the policy, revise the reward, repeat. Since Eureka and Text2Reward, many methods have added search trees, populations and verifiers, but each was tested with its own code, model and environments, so they are hard to compare.

## How it works

BIRD splits the loop into five stages: generate rewards, screen them, train policies, evaluate them and select the next starting point. A method is a short configuration that picks an option at each stage, and methods that make the same choice run the same code; 14 published methods are implemented. *Supervised* methods may rank candidates by the benchmark score. *Unsupervised* ones never see it: RDA, for example, asks a vision-language model whether the task looks done. Claude Opus 5 writes every reward and is the visual judge where one is used. The tests cover MuJoCo, Meta-World, Assistax and HumanoidBench, with matched training budgets.

## Results

- **Most methods tie.** Of six published methods, REvolve was the strongest, behind only RDA on HumanoidBench; no other method beat another with non-overlapping confidence intervals. Extra rounds helped less and less, as later rounds mostly retune the weights of a weighted-sum reward.
- **Most design choices do not help.** Of 30 choices tried on Eureka, RDA and CARD, four clearly helped: keeping the checkpoint that peaks under the candidate's own reward, summarising the feedback, using task success as fitness, and a four-turn history.
- **A few simple choices beat the field.** Hill-climbing from RDA one choice at a time on four Meta-World tasks, stopped after 24 configurations, gave ERA-U: RDA plus five choices. ERA-S changes one of them and ranks candidates by the reference reward instead of the judge. They placed first and second overall, also with the search tasks left out. The authors offer them as evidence for simple choices and search, not as methods to adopt.
- **High scores, wrong behaviour.** Two authors rated rollouts for completion and naturalness, and no method was consistently both successful and natural on Assistax and HumanoidBench. On HumanoidBench, 70 of 73 naturalness ratings were 0. The 9 of 67 learned walk and crawl policies that passed 75% of the reference reward were all judged unnatural, and scripted policies that hop backwards or rock in place score as well. On Assistax's scratch-itch task, a policy that scored well at one point pressed on the patient's arm with over 3 kN. The visual judge's error almost doubles on high-scoring policies, where telling good from very good matters most.

The authors expect stronger IRD methods to widen the gap between score and naturalness unless naturalness becomes part of the objective, and caution against model feedback as the only oversight for automated improvement.

## Limits

- The human ratings come from two of the authors.
- Only robotic control, one generator and judge model, and a subset of methods were tested; compute cost was not studied.
- The benchmarks are public, so task information may have leaked into the models.
