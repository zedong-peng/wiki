---
layout: concept
areas: [agents]
title: Coding agents
---

[SWE-bench][swebench-2024] collects 2,294 real GitHub issues from 12 Python projects for a model to fix; when it came out, the best model fixed 1.96% of them. [Terminal-Bench][terminal-bench-2026] tests work on the command line. Version 2.0 has 89 tasks, and frontier models scored below 65% when it was released.

The score depends not only on the model but also on the code around it, the harness, which decides what the model sees and which tools it has. [Codex CLI][codex-cli-2026] is OpenAI's. [pi][pi-coding-agent-2025] is minimal: it leaves out sub-agents and plan mode, and you add what you need. In [DeepSeek Harness][deepseek-harness-2026] every part is a plugin.

[George Hotz][geohot-ai-is-smarter-than-me-2026] says Gemini Neon was the first AI to beat him at writing [GPU kernels](../../infrastructure/agents-writing-kernels/) ([figure](../ai-is-smarter-than-me/) · [follow-up][geohot-get-in-losers-2026]).

{% include refs.md %}
