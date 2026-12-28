---
topic: agents
ref: cherny-lesse-interview-2026
parent: agents/coding-agents
title: Boris Cherny and Katelyn Lesse on Claude Code
description: Claude Code's creator and the head of Claude platform engineering on what the model has made unnecessary. An interview from 20 December 2026.
---

Boris Cherny created and leads Claude Code; Katelyn Lesse leads engineering for the Claude platform. Both work at Anthropic, and the figures below are what they said in conversation; of these, Anthropic has also published [the cut of over 80% of the system prompt](https://claude.com/blog/the-new-rules-of-context-engineering-for-claude-5-generation-models). Times link to the video.

## The harness

- **Cherny expects much of it to go.** The team keeps deleting what the model no longer needs: about 80% of the system prompt with Opus 5, then perhaps another 20 to 50% with Opus 5.5, and special-purpose tools. Cherny no longer uses plan mode. ([1:08:37](https://www.youtube.com/watch?v=Ghu6Od2nCuA&t=4117s))
- **Something will stay.** Cherny once thought Claude Code itself would be deleted six months after launch, but now says that some harness will be needed for a while. ([2:03:41](https://www.youtube.com/watch?v=Ghu6Od2nCuA&t=7421s))
- **It also grows.** New abilities need new tools. Agents began leaving each other notes in text files, so the team built a tool for sending messages. ([2:05:23](https://www.youtube.com/watch?v=Ghu6Od2nCuA&t=7523s))
- **At least 80% of the experience is the model**, by Cherny's estimate. ([2:07:09](https://www.youtube.com/watch?v=Ghu6Od2nCuA&t=7629s)) Lesse adds that some parts, such as carrying out the clicks a model asks for, are always needed. ([2:08:09](https://www.youtube.com/watch?v=Ghu6Od2nCuA&t=7689s))

## Several agents

- **More agents do not make most problems easier.** They mainly save time on work that can be split, such as moving a code base from COBOL to Java. ([58:47](https://www.youtube.com/watch?v=Ghu6Od2nCuA&t=3527s))
- **The gain in intelligence is "quite slight."** Cherny puts it down to more tokens and to separate contexts, and says that telling one agent to keep trying gives roughly the same result. ([1:01:33](https://www.youtube.com/watch?v=Ghu6Od2nCuA&t=3693s))
- **Lesse sees more in it.** Very broad problems need more expertise than one context can hold. ([1:01:45](https://www.youtube.com/watch?v=Ghu6Od2nCuA&t=3705s)) Giving some agents other jobs, such as grading or advising, did much better than having all of them execute, for the same number of tokens. ([55:59](https://www.youtube.com/watch?v=Ghu6Od2nCuA&t=3359s))
- **Fixed roles are out of date.** Instead of a hand-written "front-end engineer" or "Git expert", Claude should set up the agents it needs. ([1:07:00](https://www.youtube.com/watch?v=Ghu6Od2nCuA&t=4020s))

## Memory and search

- **Memory took years.** Early models remembered the wrong things: asked to make one button red, Claude noted that buttons should always be red. It took a lot of training; what remains is text files the model writes and searches. ([2:09:05](https://www.youtube.com/watch?v=Ghu6Od2nCuA&t=7745s))
- **Finding code needs only grep.** Claude Code had a vector database for this and dropped it. ([2:10:56](https://www.youtube.com/watch?v=Ghu6Od2nCuA&t=7856s))

## How they work

- **Claude has written all of Claude Code for about a year.** ([5:08](https://www.youtube.com/watch?v=Ghu6Od2nCuA&t=308s)) Cherny stopped reading the code about six months ago. ([1:10:55](https://www.youtube.com/watch?v=Ghu6Od2nCuA&t=4255s))
- **Review is automatic.** Checks learn from every past incident. Cherny recalls about ten times as much code as at the start of the year, with far fewer incidents, but is unsure of the exact figure. ([1:11:34](https://www.youtube.com/watch?v=Ghu6Od2nCuA&t=4294s))
- **New ideas are still people's work**, and what the model is worst at. ([43:55](https://www.youtube.com/watch?v=Ghu6Od2nCuA&t=2635s))
- **Experts still matter.** Lesse's team hires people who know networks deeply for problems the model cannot solve yet. ([1:15:55](https://www.youtube.com/watch?v=Ghu6Od2nCuA&t=4555s)) Coding interviews are gone; candidates solve problems with Claude. ([1:19:41](https://www.youtube.com/watch?v=Ghu6Od2nCuA&t=4781s))
- **The platform's API moved to Rust**, though nobody on the team had used it: 70% less CPU, 80% less memory, 20% less latency. ([2:14:57](https://www.youtube.com/watch?v=Ghu6Od2nCuA&t=8097s))

## What to keep in mind

- Both speakers work on the product they describe, and they give no data for the claims about agents and search.
- The claim about search is about code in Claude Code. It does not cover other kinds of documents.
- A [headline in Chinese media](https://www.qbitai.com/2026/12/519770.html) summed the interview up as "multi-agent shows no emergence, RAG is worse than plain text, good frameworks are all deleting their harness". Cherny said slight, not none; spoke of code, not RAG in general; and described Claude Code, not every framework.
