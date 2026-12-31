---
layout: concept
areas: [agents]
title: Coding agents
---

[SWE-bench][swebench-2024] collects 2,294 real GitHub issues from 12 Python projects for a model to fix; when it came out, the best model fixed 1.96% of them. [Terminal-Bench][terminal-bench-2026] tests work on the command line. Version 2.0 has 89 tasks, and frontier models scored below 65% when it was released.

The score depends not only on the model but also on the code around it, the harness, which decides what the model sees and which tools it has. [Codex CLI][codex-cli-2026] is OpenAI's. [pi][pi-coding-agent-2025] is minimal: it leaves out sub-agents and plan mode, and you add what you need. In [DeepSeek Harness][deepseek-harness-2026] every part is a plugin. [Freehand][freehand-2026] pushes minimalism further—giving the model only a shell, its own memory, and a meter—and beats each frontier model's first-party harness (Codex, Claude Code, Gemini CLI) across all 11 settings by 5.1 points on average at 45% lower cost, though first-party harnesses still win for weaker models.

Each part of a harness assumes something the model cannot do on its own, and [the assumption goes stale as models improve][anthropic-harness-design-2026]. So when a new model comes out, try removing parts, one at a time. Anthropic [removed over 80% of Claude Code's system prompt][anthropic-context-rules-2026] for its Claude 5 models with no measurable loss on its coding evaluations, and its creator [hopes the harness will keep getting simpler][cherny-lesse-interview-2026] ([notes](../cherny-lesse-interview/)).

[George Hotz][geohot-ai-is-smarter-than-me-2026] says Gemini Neon was the first AI to beat him at writing [GPU kernels](../../infrastructure/agents-writing-kernels/) ([figure](../ai-is-smarter-than-me/) · [follow-up][geohot-get-in-losers-2026]).

{% include refs.md %}
