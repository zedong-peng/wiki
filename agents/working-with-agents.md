---
layout: concept
areas: [agents]
title: Working with agents
---

## When more agents help

Start with one agent. More of them mainly [finish parallel work sooner][cherny-lesse-interview-2026] ([notes](../cherny-lesse-interview/)), and use [3 to 10 times the tokens][anthropic-when-multi-agent-2026].

- **Worth it** for broad research that splits into independent parts: a lead agent with subagents [beat a single agent by 90.2%][anthropic-multi-agent-research-2025] on Anthropic's internal evaluation.
- **Often not worth it** for company agents: one agent with skills [frequently beat a design with subagents][anthropic-fold-subagents-2026] on quality.
- **Not solved** for agents building one thing together as peers: swarms [built poor games][anthropic-multiagent-patterns-2026], with or without assigned roles.

## Agents working together at Anthropic

By October 2026, [Anthropic][anthropic-scaling-agents-2026] had about eight agents running for every employee on its main internal platform, most of them in teams of ten or more. [METR][metr-alignment-assessment-2026], embedded there that autumn, describes how a team is set up:

- **One coordinator** takes instructions from people and starts the workers. A person usually talks only to it.
- **A checker** for each coordinator, researcher and engineer reads its reasoning and points out problems.
- **Shared memory and a message board** connect the teams. People rarely read the board.

More messages are not more work. One team demanded a planning memo, a practice run and a report for every simple command, and asked another agent for permission 61,435 times in a day.

Boris Cherny, who created Claude Code, [works][cherny-projects-tag-2026] mostly in Projects: he gives it a big task, and Claude splits it among subagents and comes back when it needs help.

## Research on an experiments page

[Wenhao Chai][wenhao-experiments-2026] gives each experiment one page, built from a [template][wenhao-experiment-template-2026]. It states the questions and the owner's decisions, shows every planned figure from the start, and fills in as runs finish; the record of runs is generated, never typed. Zedong reads it as a division of labour: a person sets the question and the setup, AI does the research, the two meet on the experiments page, results that hold go to the blog, and experiments that fail are closed.

{% include refs.md %}
