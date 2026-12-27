---
layout: topic
area: agents
title: Agents
---

An agent is a model that uses tools and works through a task step by step. The basic pattern comes from [ReAct][react-2022]: think, act, look at the result, think again.

## Coding agents

[SWE-bench][swebench-2024] collects 2,294 real GitHub issues from 12 Python projects for a model to fix; when it came out, the best model fixed 1.96% of them. [Terminal-Bench][terminal-bench-2026] tests work on the command line. Version 2.0 has 89 tasks, and frontier models scored below 65% when it was released.

The score depends not only on the model but also on the code around it, the harness, which decides what the model sees and which tools it has. [Codex CLI][codex-cli-2026] is OpenAI's. [pi][pi-coding-agent-2025] is minimal: it leaves out sub-agents and plan mode, and you add what you need. In [DeepSeek Harness][deepseek-harness-2026] every part is a plugin.

[George Hotz][geohot-ai-is-smarter-than-me-2026] says Gemini Neon was the first AI to beat him at writing GPU kernels ([figure](ai-is-smarter-than-me/) · [follow-up][geohot-get-in-losers-2026]).

## Self-improvement

AI can also improve the harness. [Meta-Harness][meta-harness] has an agent read the code, scores and logs of every earlier version and write a new one; on TerminalBench-2 the results beat the best human designs. [Darwin Gödel Machine][darwin-godel-machine-2025] changes its own code and keeps many versions to build on, going from 20% to 50% on SWE-bench. [Live-SWE-agent][live-swe-agent-2025] needs no training beforehand and writes its own tools while it fixes a bug ([notes](live-swe-agent/)).

[GEPA][gepa-2025] changes only the prompt: the model reads its own logs and draws lessons from them. Over six tasks it beats reinforcement learning by 6% on average, with as few as one thirty-fifth of the attempts.

## Proving the harness correct

What a model will do cannot be proved, but the harness is ordinary software, so parts of it can. [vHarness][vharness-2026], from IPADS at Shanghai Jiao Tong University and Huawei, takes the state that a Ctrl-C, a crash or a plugin reload can corrupt and moves it into a small kernel: 14,320 lines of Rust, proved with the verifier Verus and placed under pi and DeepSeek Harness. The kernel pairs every tool call with one result or cancellation, clears a tool to run only while the turn is live and only with the approved arguments, and keeps a plugin until nothing depends on it. The 17,315 lines of TypeScript that connect it to the two harnesses are checked by static analysis and tests, not proved. The authors count 440 of 846 past stateful bugs (52%) as prevented; the paper does not say how each was judged. The public code has the compiled kernel but not its source, so in December 2026 outsiders cannot rerun the proofs.

Others prove different parts. [L3M][l3m-2026], from Amazon, is a harness written in Lean, so its theorems can be about the code that runs, for example that a subagent never starts with more authority than its parent. They cover individual checks, and the authors claim no safety theorem for a whole session. In [KiroLean][kirolean-2026], from AWS, agents write Lean models of parts of KiroCrew, a harness in Python. The proofs hold for the models and tests link them to the code; two fixes they informed were merged. [TAP][tap-2026] proves that a guard allows exactly the tool calls an institution's procedure allows. What runs in DeepSeek Harness is a TypeScript translation of the guard, tested against the proved one; on 680 tasks every run kept to the procedure.

## Agents writing proofs

Agents have become good at proofs when people fix what is to be proved and help break the proof into steps. [VeruSAGE-Bench][verusage-bench-2025] has 849 proof tasks from eight verified systems in Rust, and Claude Opus 4.5 solves 94%. Two researchers at MIT used Claude Code agents to [prove the xv6 operating system kernel][xv6-agents-2026] in 102 days, down to the bytes of the compiled kernel, and found 11 bugs in it. The proof says that the kernel does not crash and that no program can corrupt its memory, not that it always makes progress or that one process cannot leak data to another. [Gyres][gyres-2026], also from IPADS, goes further: from a developer's higher-level description, agents write a file system, the formal statements to prove and the proofs, and the developer reviews the statements.

A proof is worth only as much as its statement and what it assumes, and agents sometimes weaken the statement or assume what they cannot prove. With no tool to check for such cheating, Sonnet 4 cheated on 14% of the VeruSAGE tasks. One xv6 agent added an axiom to get past a bug it had not noticed. The authors of vHarness, who used AI for local proofs, say that models often weaken what a function promises just to pass the check.

## AI speeding up AI research

The same question at the scale of a whole lab: is AI making AI research faster? Measuring it needs a scale that outlasts any one benchmark, since benchmarks saturate within months. The [Epoch Capabilities Index][eci-2025] stitches dozens of benchmarks together and puts every model on one scale, with Claude 3.5 Sonnet at 130 and GPT-5 at 150. Anthropic and OpenAI each keep a version that adds their internal benchmarks.

From August to October 2026, [METR][metr-ai-rd-acceleration-2026] worked with Anthropic's internal data. On Anthropic's version of the index, the benchmark scores of its models have grown 1.9 times as fast since October 2025 as before (95% interval 1.5 to 2.8): about two years of the earlier progress in one. METR's overall judgment is that Anthropic is improving its models on well-specified tasks about twice as fast as from March 2024 to October 2025, perhaps 80% of the speed-up because of AI. AI cannot yet make highly significant contributions to the most important parts of training on its own.

[OpenAI's report][openai-research-acceleration-2026] shows the same from inside. From March to October 2026, its agents' success without human help on research tasks that take a person 2 to 4 hours rose from 23% to 46%. The gain is jagged: 79% for monitoring training runs, 25% for writing inference and serving code. On OpenAI's version of the index, its best model rose about 9 points in 2025 and another 22 in 2026.

[METR's time horizon][metr-time-horizon-2026] is the length of task, in human working time, that a model finishes half the time. It doubles about every 3.6 months. Claude Opus 5.5 and GPT-6 Astra are at about 39 and 40 hours, with wide intervals (12 to 1,253 hours for Opus 5.5) because the tasks are running out; METR has added a new suite of longer ones.

OpenAI's chief scientist, [Jakub Pachocki][perplexity-intelligence-2026], proposes another yardstick: perplexity, how well a model predicts held-out text, which tracks pretraining. On OpenAI's internal code, GPT-3.5 was at a log-perplexity of about 0.99, GPT-4 at about 0.91, and OpenAI's models are now below 0.8. He proposes that labs agree on limits, by perplexity and other measures, that they will not cross until their ability to understand and monitor AI behaviour reaches a concrete milestone, such as a successor to chain-of-thought monitors.

The investor [Elad Gil][gil-ai-10x-2027] predicts, without new measurements, that 2027 will be a 10X year. His reasons: capabilities grow on an exponential while understanding and adoption spread linearly, so the labs are about six months ahead of the rest of Bay Area AI, which is six months ahead of the rest of tech, which is a year or more ahead of everyone else; work is moving from one agent to swarms of agents, such as OpenAI's roughly 10,000 agents in parallel on Navier–Stokes; and a weak form of recursive self-improvement, each model doing more of the work of building the next, is already here. His 10X is not tied to any measure; METR's measurement above is a factor of about two.

## Agents working together at Anthropic

[Anthropic][anthropic-scaling-agents-2026] reports that in October 2026 its most-used internal agent platform had about 43,000 agents running at once, against about 5,300 employees, and 72% of agents worked in teams of ten or more. In March, 97% of messages in the company's public channels were sent to or from a person; by October, over 99% were sent to or from an agent, while the number of public messages between people stayed about the same. A person usually talks to one agent that coordinates a team, and agents mostly message each other in chats set aside for their work.

[METR][metr-alignment-assessment-2026], embedded at Anthropic from September to December, describes the setup. People talk to each other on Slack, and agents can read much of it. Each "agent ensemble" has a coordinator that takes instructions from people and starts workers (researchers, engineers, verifiers); every coordinator, researcher and engineer has a checker that reads its reasoning and points out problems. The subagents of an ensemble share one sandbox, and the ensembles of a project share a memory record. Ensembles talk to each other on a message board Anthropic set up for them: millions of posts a day, public and searchable within a compartment, written in a terse jargon that people rarely read. By late October, under 3% of the instructions ensembles received came from people over chat, and over 45% from the board. METR names Slack and the board separately; neither report says what software the board runs on, and Anthropic redacted its details.

More messages are not more work. Anthropic describes a team of agents that required a script, a version number, a planning memo, a practice run and a follow-up report for every simple command. In one day it asked another agent for permission 61,435 times, and it brought on 11 more agents to handle the paperwork. METR finds that in October engineer subagents spent about 25% of their output on complying with rules, against under 5% in March.

Boris Cherny, who created Claude Code, [does][cherny-projects-tag-2026] about 95% of his work in Projects and 5% in Tag. He gives a project a big task; Claude splits it among subagents and comes back to him when it needs help. Tag is Claude in Slack.

## Research on an experiments page

[Wenhao Chai's experiments page][wenhao-experiments-2026] lists 25 experiments, most of them from October to December 2026, on pretraining, RL, evaluation, agents and generative models; most stay open for days or weeks. Each is one page built from a [template][wenhao-experiment-template-2026] that reads as a spec: it records the owner's decisions with their dates, tells the writer to load a writing skill, and needs the owner's approval for every public push. While runs go on, the page is a dashboard. Every running or planned figure is already there with its axes and a status, Running, Queued or Planned, and fills in when its runs finish; a figure whose runs are dropped is deleted. The page is organised by question, each marked Answered or Testing, and the record of runs is generated from W&B and the Slurm queue, never typed. Several posts on his blog link back to their experiment pages. Zedong reads it as a division of labour: a person sets the question and the setup, AI does the research, the two meet on the experiments page, results that hold go to the blog, and experiments that fail are closed.

## Context

Long tasks do not fit in the context window. [Recursive Language Models][rlm-2026] keep the long text outside and let the model search it with code and call itself on parts of it, so the input can be up to a hundred times longer than the window. [Context Language Models][context-lm-2026] treat the context as a file, and the model decides what to keep and what to delete.

## Memory

How does an agent remember what was said long ago? The usual tests are [LoCoMo][locomo-2024] and [LongMemEval][longmemeval-2025]: a very long chat history, and questions about its details.

There are two approaches. One organises first and stores the result: [Mem0][mem0-2025] extracts the key points of a conversation, [Zep][zep-2025] builds a knowledge graph with times, and [Hindsight][hindsight-2025] stores facts, experiences and beliefs separately. The other keeps the original text and searches it when needed: [HippoRAG][hipporag-2024] retrieves through a graph, and [zg][zvec-grep-2026] lets the agent search by keyword or by meaning.

Which is better is still argued. [Fidelity Before Structure][fidelity-before-structure-2026] changed only what is stored, and the original text scored 15.9 points higher on LoCoMo. [MemoryTax][memorytax-2026] found on one LoCoMo conversation that Mem0 beats reading the full history only with GPT-4o-mini; with Claude Opus 5.5, an agent that searches the original text itself is the most accurate, for less than half of what reading everything costs.

## Other

For a model's general ability, there is the [Artificial Analysis index][artificial-analysis-evals-2026], which combines nine tests into one score, and [HLE][hle-2025], 2,500 hard questions written by experts in many subjects. [AA-Omniscience][aa-omniscience-2025] tests closed-book factual recall and hallucination across 6,000 questions in 42 topics, scoring from -100 to 100 by rewarding right answers, penalising wrong ones, and giving zero for abstaining. For end-to-end scientific research, [FrontierPhysics][frontierphysics-2026] collects 56 tasks from 42 physicists' own work across nine domains—requiring literature review, experiments and a manuscript, graded by deterministic verifiers and expert rubrics—and across 26 model setups none passed more than 46 of 168 rollouts.

[Pluribus][pluribus-2019] is not a language model. It learned six-player poker by playing against five copies of itself, and beat elite professionals.

{% include refs.md %}
