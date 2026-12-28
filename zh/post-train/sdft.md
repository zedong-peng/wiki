---
topic: post-train
ref: sdft-2026
parent: post-train/continual-learning
title: Self-Distillation Enables Continual Learning（SDFT）
description: 用示范教模型时，让看过示范的同一个模型来当老师。新任务比普通微调学得好，旧能力也忘得少。
---

普通微调（SFT）让模型照抄专家的答案，而那往往和它自己会写的差很远，会伤到别的能力。SDFT 让模型从自己写的内容里学。同一个模型扮演两个角色：学生回答问题；老师的提示里多一份专家示范，给学生写的每个 token 打分。不需要奖励信号。

- **学得更好。** 学新事实时，细节全对的占 89%，SFT 是 80%。
- **忘得更少。** 依次学三项技能，它保住了前面的；SFT 一开始学下一项，前一项就掉。
- **适合较大的模型。** 科学题上，3B 不如 SFT，7B 和 14B 更好，因为老师得能从提示里的示范学会。

计算量约为 SFT 的 2.5 倍，也很难带来大的行为变化。[后来的一篇对比](../when-cl-requires-learning/)测的是同名的另一个版本。
