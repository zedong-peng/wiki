---
layout: concept
areas: [agents]
title: Working with agents
---

## When more agents help

For most problems one agent is enough, [says Boris Cherny][cherny-lesse-interview-2026], who created Claude Code: more agents mainly finish parallel work sooner, and the gain in intelligence is slight, coming from more tokens and from separate context windows ([notes](../cherny-lesse-interview/)). Anthropic's published results fit this only in part.

- **Broad research gains.** On an internal research evaluation, Opus 4 leading Sonnet 4 subagents [beat Opus 4 alone by 90.2%][anthropic-multi-agent-research-2025]. On BrowseComp, the number of tokens used explained 80% of the variance in performance by itself.
- **It costs more.** Several agents use [3 to 10 times the tokens][anthropic-when-multi-agent-2026] of one agent on the same task. The same post says that the main benefit of running them in parallel is thoroughness, not speed.
- **Company agents often do better as one.** In several enterprise deployments, a single agent with skills [frequently beat a design with subagents][anthropic-fold-subagents-2026] on quality, often at lower cost and latency. Subagents still suit parallel work, and tasks that would overfill one context.
- **Working as peers is hard.** Swarms of agents [built poor games][anthropic-multiagent-patterns-2026] in 12 hours, whether or not they were given roles or a CEO. Searching for software vulnerabilities, where agents depend less on each other, 45 agents sharing a forum found about as many per token as independent ones in the same directories, and mostly different ones.

## Agents working together at Anthropic

[Anthropic][anthropic-scaling-agents-2026] reports that in October 2026 its most-used internal agent platform had about 43,000 agents running at once, against about 5,300 employees, and 72% of agents worked in teams of ten or more. In March, 97% of messages in the company's public channels were sent to or from a person; by October, over 99% were sent to or from an agent, while the number of public messages between people stayed about the same. A person usually talks to one agent that coordinates a team, and agents mostly message each other in chats set aside for their work.

[METR][metr-alignment-assessment-2026], embedded at Anthropic from September to December, describes the setup. People talk to each other on Slack, and agents can read much of it. Each "agent ensemble" has a coordinator that takes instructions from people and starts workers (researchers, engineers, verifiers); every coordinator, researcher and engineer has a checker that reads its reasoning and points out problems. The subagents of an ensemble share one sandbox, and the ensembles of a project share a memory record. Ensembles talk to each other on a message board Anthropic set up for them: millions of posts a day, public and searchable within a compartment, written in a terse jargon that people rarely read. By late October, under 3% of the instructions ensembles received came from people over chat, and over 45% from the board. METR names Slack and the board separately; neither report says what software the board runs on, and Anthropic redacted its details.

More messages are not more work. Anthropic describes a team of agents that required a script, a version number, a planning memo, a practice run and a follow-up report for every simple command. In one day it asked another agent for permission 61,435 times, and it brought on 11 more agents to handle the paperwork. METR finds that in October engineer subagents spent about 25% of their output on complying with rules, against under 5% in March.

Boris Cherny [does][cherny-projects-tag-2026] about 95% of his work in Projects and 5% in Tag. He gives a project a big task; Claude splits it among subagents and comes back to him when it needs help. Tag is Claude in Slack.

## Research on an experiments page

[Wenhao Chai's experiments page][wenhao-experiments-2026] lists 25 experiments, most of them from October to December 2026, on [pretraining](../../pretrain/), [RL](../../post-train/reinforcement-learning/), evaluation, agents and generative models; most stay open for days or weeks. Each is one page built from a [template][wenhao-experiment-template-2026] that reads as a spec: it records the owner's decisions with their dates, tells the writer to load a writing skill, and needs the owner's approval for every public push. While runs go on, the page is a dashboard. Every running or planned figure is already there with its axes and a status, Running, Queued or Planned, and fills in when its runs finish; a figure whose runs are dropped is deleted. The page is organised by question, each marked Answered or Testing, and the record of runs is generated from W&B and the Slurm queue, never typed. Several posts on his blog link back to their experiment pages. Zedong reads it as a division of labour: a person sets the question and the setup, AI does the research, the two meet on the experiments page, results that hold go to the blog, and experiments that fail are closed.

{% include refs.md %}
