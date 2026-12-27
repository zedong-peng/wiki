---
topic: agents
ref: live-swe-agent-2025
parent: agents/self-improvement
title: Live-SWE-agent
description: A coding agent that starts with only a shell and writes its own tools while it works on a bug. Strong models gain from this; weak ones can get much worse.
---

## Background

Coding agents usually come with a fixed set of tools chosen by people. Agents that improve themselves, such as the Darwin Gödel Machine, search for a better design beforehand, which can take hundreds of hours, and then use the same result on every problem.

## How it works

Live-SWE-agent is built on mini-SWE-agent, about 100 lines of code with access to bash and nothing else. It makes two changes, both in the prompts:

1. The opening prompt says the agent may write its own tools as scripts, and that they need not be general.
2. After each step, a short message asks it to consider whether a tool would help now.

The agent then writes what the problem calls for: an editor that reports when a replacement did not match, a search that skips irrelevant folders, or a reader for one project's unusual file format. There is no training.

## Results

Share of problems solved (%), one attempt each, on SWE-bench Verified:

| Model | mini-SWE-agent | Live-SWE-agent |
|---|---|---|
| GPT-5-Mini | 59.8 | 63.0 |
| GPT-5 | 65.0 | 68.4 |
| Claude 4.5 Sonnet | 70.6 | 75.4 |
| Gemini 3 Pro | 74.2 | 77.4 |

- **Cost** per problem changed little, from $0.56 to $0.68 with Claude 4.5 Sonnet and slightly down with GPT-5.
- **The reminder matters.** On 50 problems, the agent solved 62% without tools, 64% with only the opening prompt and 76% with the reminder as well.
- **Against agents improved beforehand**, it solved 65.0% of a 60-problem subset; the best of the others solved 56.7% after 512 hours of search.

## Limits

- **It does not learn across problems.** Tools are thrown away when a problem ends. Keeping them is left to future work.
- **Weak models can get worse.** On the same 50 problems, GPT-5-Nano fell from 44% to 14%, often stuck in a loop.
- The ablation and the comparison of weak and strong models use only those 50 problems, so small differences there mean little.
- The scores date from November 2025.
