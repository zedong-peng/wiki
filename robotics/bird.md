---
topic: robotics
ref: bird-2026
title: "A Bird's-Eye View of Iterative Reward Design (BIRD)"
description: Anthropic puts published methods for letting language models write and revise reinforcement-learning rewards into one codebase. Under matched conditions most methods tie, most design choices do not help, and a few simple ones do. High benchmark scores still do not mean the robot behaves as intended.
---

## The problem

In reinforcement learning (RL), a policy, the network that controls a robot, learns by maximising a reward function. Writing a reward that is easy to optimise and still produces the intended behaviour usually takes expert trial and error. **Iterative reward design (IRD)** automates this loop with a language model: propose reward code, train a policy on it, evaluate the policy, revise the reward, and repeat. Eureka and Text2Reward started this line of work, and many later methods added search trees, evolutionary populations, verifiers and new kinds of feedback.

These methods are hard to compare, because they differ in implementation, in the model behind them, in what feedback they may use, and in the environments they are tested on. BIRD (Benchmark for Iterative Reward Design), from the Anthropic Fellows Program and Anthropic, puts them on common ground.

## How BIRD works

The authors split the IRD loop into five stages: reward generation, reward verification, policy training, reward evaluation and reward selection. Each published method becomes a short YAML configuration that records its choice at each stage. Where two methods make the same choice, they share the same code, so differences in implementation do not become confounders. BIRD represents 14 IRD methods in this way.

Methods also differ in what they may see. **Supervised** methods can rank candidate rewards by the environment's benchmark score. **Unsupervised** methods never see it; RDA, for example, has a vision-language model rate task completion from frames of the policy's rollout.

The experiments use four environment suites, MuJoCo, Meta-World MT10, Assistax and HumanoidBench, under matched policy-training budgets. Every reward is written by Claude Opus 5, which is also the vision-language judge for RDA and for the authors' own recipes.

## Findings

**1. Most published methods perform about the same.** Six published methods were compared. REvolve was strongest across the suites, falling behind only RDA on HumanoidBench. Apart from that, "no other method consistently outperforms any other with non-overlapping CIs, suggesting these methods are surprisingly similar performance-wise." RDA, the only unsupervised method in the comparison, was less consistent on Assistax and HumanoidBench, where judging success from video alone is hard. Extra iterations brought diminishing returns, probably because later rounds mostly retune the coefficients of rewards written as weighted sums.

**2. Most design choices do not reliably help.** The authors ablated 30 design choices across baselines and tasks. "Most choices do not consistently improve performance over the baseline, including many of our own proposals." Only four clearly helped: keeping the policy checkpoint with the highest return under the candidate's own reward, giving feedback in summarised form, using task success as the candidate's fitness, and a four-turn history. Their conclusion: "additional algorithmic complexity does not reliably improve IRD."

**3. A few simple choices, combined, beat the published methods.** Starting from RDA, the authors hill-climbed by changing one choice at a time on four Meta-World tasks, and stopped after 24 configurations. The result, **ERA-U**, adds five choices to RDA, among them RF-Agent's design thought, the peak own-reward checkpoint, and keeping the incumbent unless it is beaten. **ERA-S** is ERA-U with one change: candidates are ranked by the reference reward instead of the vision-language model's completion rating. In a pooled Bradley–Terry ranking, ERA-S and ERA-U came first and second. ERA-S beat REvolve, the strongest supervised baseline, and ERA-U beat RDA, both with non-overlapping confidence intervals. The ranking holds when the development tasks are excluded. The authors present the two recipes as evidence that simple choices and a small search go a long way, not as methods to adopt; they expect further search to surpass them.

**4. Higher scores do not mean the intended behaviour.** Two authors rated rollouts for completion (was the task done?) and naturalness (was it done as expected?). None of the methods, ERA-U and ERA-S included, achieved consistent success and naturalness on Assistax and HumanoidBench.

- On HumanoidBench, 70 of 73 naturalness ratings were 0, all given with high confidence. IRD policies on walk and crawl flail; of 67 learned policies, the 9 that exceeded 75% of the reference reward were all judged unnatural. Scripted policies that hop facing backwards or rock in place reach comparable reward.
- On Assistax's scratch-itch task, a policy scored well on the reference reward while at one point applying over 3 kN of force to the patient's arm.
- Human completion ratings track benchmark scores closely on Meta-World (ρ = 0.78) but weakly on Assistax (0.36) and HumanoidBench (0.26). The two raters agreed more on completion (ρ = 0.83) than on naturalness (ρ = 0.54).
- The vision-language judge (Opus 5) matches human raters on low-scoring policies, but on high-scoring ones its deviation from the benchmark score almost doubles, to about 0.42. It is "least reliable where it matters most: telling a good policy from a very good one." It also scored clips whose camera view hid the task outcome.

## Discussion

The authors draw "two small bitter lessons": language-model search can beat hand-written rewards, and search over the design of the reward-design procedure itself is productive, so empirical search deserves a larger role. But better search helps only if the objective captures what is wanted. They hypothesise that stronger IRD methods "will widen rather than close the gap between score and naturalness" unless naturalness becomes part of the objective or the feedback. They also caution against trusting model-based feedback as the only oversight for autonomous improvement.

## Limits

- The human ratings come from two authors and may not represent broader preferences.
- Only a subset of IRD methods is evaluated; specialised ones such as LIMEN and Auto-MC are left out.
- Compute efficiency is not studied.
- ERA-U and ERA-S come from a deliberately small search.
- The generator and judge models were not varied, and benchmark information may have leaked into the models.
- All evaluation is on robotic control.

## Sources

- Paper: [arXiv:2610.04364](https://arxiv.org/abs/2610.04364), 3 October 2026, 30 pages.
- Code: [safety-research/bird](https://github.com/safety-research/bird).
