---
layout: concept
areas: [agents]
title: Coding agents
---

[SWE-bench][swebench-2024] collects 2,294 real GitHub issues from 12 Python projects for a model to fix; when it came out, the best model fixed 1.96% of them. [Terminal-Bench][terminal-bench-2026] tests work on the command line. Version 2.0 has 89 tasks, and frontier models scored below 65% when it was released.

The score depends not only on the model but also on the code around it, the harness, which decides what the model sees and which tools it has. [Codex CLI][codex-cli-2026] is OpenAI's. [pi][pi-coding-agent-2025] is minimal: it leaves out sub-agents and plan mode, and you add what you need. In [DeepSeek Harness][deepseek-harness-2026] every part is a plugin.

Each part of a harness, writes [Prithvi Rajasekaran][anthropic-harness-design-2026] at Anthropic, assumes something the model cannot do on its own, and the assumption goes stale as models improve. The harness had a planner, a generator and an evaluator. Asked for a game maker, Opus 4.5 alone took 20 minutes and $9, and the game did not work; the full harness took 6 hours and $200, and it did. A first attempt to simplify it cut too much at once and lost performance, so parts were then removed one at a time; with Opus 4.6, splitting the work into sprints was no longer needed. The post concludes that the space of useful harnesses does not shrink as models improve; it moves.

Claude Code has been cutting too: for Opus 5 and Fable 5, Anthropic [removed over 80% of its system prompt][anthropic-context-rules-2026] with no measurable loss on its coding evaluations. Boris Cherny, who created Claude Code, [hopes its harness will keep getting simpler][cherny-lesse-interview-2026] ([notes](../cherny-lesse-interview/)).

[George Hotz][geohot-ai-is-smarter-than-me-2026] says Gemini Neon was the first AI to beat him at writing [GPU kernels](../../infrastructure/agents-writing-kernels/) ([figure](../ai-is-smarter-than-me/) · [follow-up][geohot-get-in-losers-2026]).

{% include refs.md %}
