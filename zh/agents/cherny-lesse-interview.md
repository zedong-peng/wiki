---
topic: agents
ref: cherny-lesse-interview-2026
parent: agents/coding-agents
title: Boris Cherny 和 Katelyn Lesse 谈 Claude Code
description: Claude Code 的作者和 Claude 平台工程负责人谈，模型变强以后，哪些东西不再需要。2026 年 12 月 20 日的访谈。
---

Boris Cherny 是 Claude Code 的作者和负责人，Katelyn Lesse 负责 Claude 平台的工程。两人都在 Anthropic，下面的数字是他们在谈话中说的；其中，[系统提示词删掉 80% 以上](https://claude.com/blog/the-new-rules-of-context-engineering-for-claude-5-generation-models)这一条 Anthropic 也公开写过。时间点链接到视频。

## Harness

- **Cherny 认为很多东西会消失。** 模型不再需要的，团队就不断删：Opus 5 时删了约 80% 的系统提示词，Opus 5.5 时大概又删了 20% 到 50%，专用工具也在删。Cherny 自己早就不用计划模式了。（[1:08:37](https://www.youtube.com/watch?v=Ghu6Od2nCuA&t=4117s)）
- **但总会留下一些。** Cherny 原以为 Claude Code 发布六个月后就会被删掉，现在认为，一段时间内总还需要某种 harness。（[2:03:41](https://www.youtube.com/watch?v=Ghu6Od2nCuA&t=7421s)）
- **它也在长。** 模型有了新能力，就要有新工具。agent 开始用文本文件互相留话，团队就做了一个发消息的工具。（[2:05:23](https://www.youtube.com/watch?v=Ghu6Od2nCuA&t=7523s)）
- **体验至少 80% 来自模型**，这是 Cherny 的估计。（[2:07:09](https://www.youtube.com/watch?v=Ghu6Od2nCuA&t=7629s)）Lesse 补充说，有些部分永远需要，比如替模型执行它要求的点击。（[2:08:09](https://www.youtube.com/watch?v=Ghu6Od2nCuA&t=7689s)）

## 多个 agent

- **多数问题不会因为多加 agent 就变容易。** 主要的好处是，能拆开的活干得更快，比如把代码从 COBOL 迁到 Java。（[58:47](https://www.youtube.com/watch?v=Ghu6Od2nCuA&t=3527s)）
- **智力上的提升“相当小”。** Cherny 认为它来自更多的 token 和分开的上下文；让一个 agent 继续努力，结果也差不多。（[1:01:33](https://www.youtube.com/watch?v=Ghu6Od2nCuA&t=3693s)）
- **Lesse 更看好一些。** 范围很广的问题，需要的专业知识一个上下文装不下。（[1:01:45](https://www.youtube.com/watch?v=Ghu6Od2nCuA&t=3705s)）让一部分 agent 去打分、当顾问，而不是全都埋头执行，用同样多的 token，效果好得多。（[55:59](https://www.youtube.com/watch?v=Ghu6Od2nCuA&t=3359s)）
- **固定角色过时了。** 不用再手写“前端工程师”“Git 专家”，让 Claude 按需要自己组建 agent。（[1:07:00](https://www.youtube.com/watch?v=Ghu6Od2nCuA&t=4020s)）

## 记忆和搜索

- **记忆做了好几年。** 早期的模型会记错重点：让它把一个按钮改成红色，它记成按钮永远要是红色。为此做了大量训练，最后留下的只是模型自己写、自己搜的文本文件。（[2:09:05](https://www.youtube.com/watch?v=Ghu6Od2nCuA&t=7745s)）
- **找代码用 grep 就够了。** Claude Code 以前为此用过向量数据库，后来不用了。（[2:10:56](https://www.youtube.com/watch?v=Ghu6Od2nCuA&t=7856s)）

## 他们怎么工作

- **约一年来，Claude Code 的代码全由 Claude 写。**（[5:08](https://www.youtube.com/watch?v=Ghu6Od2nCuA&t=308s)）Cherny 大约六个月前就不再读代码了。（[1:10:55](https://www.youtube.com/watch?v=Ghu6Od2nCuA&t=4255s)）
- **代码审查是自动的。** 检查系统会从过去的每次事故里学习。Cherny 记得代码量大约是年初的十倍，事故却少了很多，但说不准确切数字。（[1:11:34](https://www.youtube.com/watch?v=Ghu6Od2nCuA&t=4294s)）
- **想新点子还是人的事**，也是模型最弱的地方。（[43:55](https://www.youtube.com/watch?v=Ghu6Od2nCuA&t=2635s)）
- **专家仍然重要。** 有些问题模型还解决不了，Lesse 的团队为此招了精通网络的人。（[1:15:55](https://www.youtube.com/watch?v=Ghu6Od2nCuA&t=4555s)）编程面试取消了，改成让候选人和 Claude 一起解决问题。（[1:19:41](https://www.youtube.com/watch?v=Ghu6Od2nCuA&t=4781s)）
- **平台的 API 换成了 Rust**，而团队里原本没人写过：CPU 用量降了 70%，内存降了 80%，延迟降了 20%。（[2:14:57](https://www.youtube.com/watch?v=Ghu6Od2nCuA&t=8097s)）

## 读的时候要注意

- 两人讲的是自己做的产品，关于 agent 和搜索的说法都没有给数据。
- 关于搜索的说法，只针对 Claude Code 里的代码，不包括别的文档。
- [量子位的标题](https://www.qbitai.com/2026/12/519770.html)把访谈概括成“多Agent没涌现，RAG不如纯文本，好框架都在狂删Harness”。Cherny 说的是提升很小，不是没有；说的是代码，不是所有 RAG；讲的是 Claude Code，不是所有框架。
