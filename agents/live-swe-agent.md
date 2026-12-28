---
topic: agents
ref: live-swe-agent-2025
parent: agents/self-improvement
title: Live-SWE-agent
description: A coding agent that starts with only a shell and writes its own tools while it works on a bug. Strong models gain from this; weak ones can get much worse.
---

Live-SWE-agent starts with only a shell and writes its own tools as scripts while it works on a bug. There is no training: the prompt says it may write tools, and a reminder after each step asks whether one would help now.

- **It helps strong models.** On SWE-bench Verified it solved 3 to 5 points more than the same agent without tools, at a similar cost; Claude 4.5 Sonnet went from 70.6% to 75.4%.
- **The reminder does most of the work.** On 50 problems, the opening prompt alone gave 64%, against 62% without tools; with the reminder it was 76%.
- **It can hurt weak models.** GPT-5-Nano fell from 44% to 14% on those problems, often stuck in a loop.

Tools are thrown away after each problem, so it does not learn from one to the next.
