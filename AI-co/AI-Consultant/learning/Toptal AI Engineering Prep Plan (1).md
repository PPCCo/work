# Toptal AI Engineering Prep Plan

Dec 17, 2026 · @Abbas

## The screen you are preparing for

Toptal’s two steepest cuts come first: the language interview and the skills review. Train for those as seriously as for AI architecture.

| Stage | Applicants still in | Share clearing the stage | Train with |
| --- | --- | --- | --- |
| Language and personality | 26.4% | 26% | Sessions 1, 15 |
| In-depth skill review | 7.4% | 28% | Sessions 2 to 12 |
| Live screening | 3.6% | 49% | Sessions 10, 13, 15 |
| Test project (1 to 3 weeks) | 3.2% | 89% | Sessions 11, 14 |
| Continued excellence | 3% | 94% | Client work |

The second column is from Toptal’s [screening page](https://www.toptal.com/top-3-percent); the third is derived from it. The figures cover all applicants, not AI engineers specifically. The full screen takes 3 to 8 weeks.

Candidate reports collected by [Calibrd](https://www.calibrd.com/interview-prep/toptal-interview) (updated 13 November 2026), not confirmed by Toptal:

- The developer skills review is a timed Codility test: about 3 algorithm problems in about 90 minutes.
- Some 2026 applicants were waitlisted before any screening and pointed to a separate, paid Toptal Marketplace.
- A failed stage means waiting before a retry, and reported waits vary.

Before committing months, ask Toptal three things: is the core network taking AI engineers now, how long is the retake wait, and are AI tools allowed at each stage?

Experience counts too. A [Toptal developer job post](https://remoteok.com/remote-jobs/103252-remote-azure-developer-toptal) asks for at least 3 years of professional experience. Study alone does not supply that, so look for paid or open-source work once you can ship, and treat Principal level as a later goal.

## Roadmap and how to run each session

The plan runs 40 weeks at an assumed 12 to 15 hours a week: Foundation from 4 January to 20 June 2027, then screening preparation from 21 June to 10 October 2027. Sessions F1 to F10 teach you; Sessions 0 to 15 test you.

*Diagram: Forty weeks: foundation first, then screening preparation (study roadmap · foundation, then 5 screening phases)*

1. Open a new chat, turn web search on, and paste one prompt.
2. Attempt every answer before asking for one, and write the code yourself.
3. Ask for the handoff summary at the end, and paste it under the next prompt. A new chat remembers nothing otherwise.
4. Move on only when you meet the phase exit, even if that takes extra weeks.
5. From F10 on, keep building one flagship project, the insurance claims assistant, so your sessions add up to a portfolio you can defend.

On the Free plan a long session may hit message limits; the handoff summary lets you resume in a later chat.

## Foundation: build the base first (weeks 1 to 24)

These ten sessions teach before they test, and each one ends in something you build yourself. Expect many chats per session, so paste the last handoff summary into each new one.

### F1: core Python beyond the basics (weeks 1 to 3)

```text
You are my patient Python mentor. I know basic Python and have built small hobby AI projects. Make me confident with core Python.

Teach: data structures and when to use each, comprehensions, functions in depth, iterators and generators, decorators, context managers, exceptions, files and the standard library.

One concept at a time: a short plain explanation with an example, then an exercise I attempt before you show anything. Give hints, not solutions.

Project: a command-line expense analyser that reads CSV files, handles bad rows and prints monthly reports. I write the code and you review it line by line.

Start by testing my level. End each chat with a handoff summary: done, weak spots, next step.
```

### F2: engineering habits (weeks 4 and 5)

```text
You are a senior engineer mentoring a junior. I know basic to intermediate Python. Search the web for current tool setup steps.

Teach by doing: the terminal and basic Linux, Git and GitHub (branches, pull requests, merge conflicts), virtual environments and dependencies, project layout, pytest, logging, using a debugger, linting and formatting, a simple CI pipeline.

Project: turn one of my existing scripts into a clean GitHub repository with tests, a README and CI that passes. Give me one small ticket at a time, then review it as you would a real pull request. Plant one bug for me to track down with the debugger.

End with a handoff summary.
```

### F3: advanced Python (weeks 6 to 8)

```text
You are my Python mentor. I am comfortable with core Python and Git and want professional-level skill.

Teach: classes and composition, type hints and a type checker, dataclasses and Pydantic, protocols, async and await, threads vs processes vs async, packaging.

For each: why it exists, a small example, an exercise I write myself, then review.

Project: an asynchronous tool that collects data from several public APIs with timeouts, retries, caching, rate limiting and tests. Make me explain my design choices and what happens when an API fails. End with a handoff summary.
```

### F4: data structures and algorithms (weeks 9 to 11, then 2 problems a week)

```text
You are my algorithms tutor. I write Python and am new to interview-style problems.

Teach from the ground up: Big-O, arrays and strings, hash maps and sets, stacks and queues, two pointers, sliding window, recursion, sorting and binary search, trees and graphs, introductory dynamic programming.

For each pattern: a plain explanation, one worked example, then 3 original problems from easy to medium that I solve without help. Ask me for the time and space cost every time. Revisit old patterns at random. Do not time me until I can solve easy problems reliably. End with a handoff summary listing patterns mastered and weak.
```

### F5: SQL and data (weeks 12 and 13)

```text
You are a data engineer mentoring me. I know Python and Git but little SQL. Help me set up PostgreSQL.

Teach: tables, keys and relationships, joins, grouping, window functions, indexes, transactions, reading a query plan, using a database from Python safely.

Project: a small pipeline that loads messy insurance claim data (generate fake data for me), cleans it, stores it and answers business questions. It must be safe to run twice. I write the SQL and code; you review. End with a handoff summary.
```

### F6: web APIs and deployment (weeks 14 to 16)

```text
You are a back-end engineer mentoring me. I know Python, Git, testing and basic SQL. Search the web for current FastAPI, Docker and hosting documentation.

Teach: how HTTP works, REST design, FastAPI, validation, authentication basics, database access, background tasks, environment variables and secrets, Docker, deploying to a low-cost or free host.

Project: a deployed claims-tracking API with login, tests and a very simple web page that calls it. Explain each new idea before I use it, then review my code, including security mistakes. End with a handoff summary.
```

### F7: AI and LLM concepts (weeks 17 and 18)

```text
You are my AI teacher. I have built hobby AI projects but do not fully understand how they work. I know Python. Use plain language and only the maths needed.

Teach: machine learning basics (training, testing, overfitting), neural networks, tokens, embeddings, attention and transformers, pre-training and fine-tuning, context windows, sampling and temperature, why models hallucinate, how to evaluate them.

Pair each idea with a small experiment I code, such as a next-word model from counts and a similarity search over embeddings. After each topic, make me explain it back as if to a client. Correct me precisely. End with a handoff summary.
```

### F8: building LLM applications (weeks 19 and 20)

```text
You are an LLM engineer mentoring me. I know Python, APIs and LLM concepts. Search the web for current API documentation and prices, tell me the likely cost first, and offer a free local option.

Teach by building: API calls, prompting, structured output, tool calling, streaming, errors and retries, cost per request, keeping keys safe, prompt injection basics.

Project: a service that turns messy claim emails into validated structured records. Have me build a 30-example test set and measure accuracy before and after each change. I write the code; you review. End with a handoff summary.
```

### F9: RAG and agents from scratch (weeks 21 and 22)

```text
You are my mentor for retrieval and agents. I can build basic LLM applications in Python. Search the web for current practice.

First have me build RAG without a framework: chunking, embeddings, vector search, citations, saying I do not know. Then an agent loop without a framework: tool definitions, step limits, human approval before risky actions, logging every step. Only then compare with a current framework or SDK.

Project: an assistant that answers policy questions and drafts a claim action for approval. Make me test where it fails. End with a handoff summary.
```

### F10: foundation capstone (weeks 23 and 24)

```text
You are my engineering lead. I have studied Python, testing, SQL, APIs, Docker and LLM applications.

Guide me to ship version 1 of an insurance claims assistant: API, database, document search, one agent action with human approval, an evaluation set, tests, Docker, deployment and a README.

Have me write a one-page design first. Give me one milestone at a time and review it. Do not write the code. At the end, quiz me on any line of my own code, give me a small feature to add in 45 minutes without AI help, and say honestly whether I am ready for harder, test-based training. End with a handoff summary.
```

Move on to Session 0 when the capstone runs from a fresh download, you can explain every file, and you pass the 45-minute change.

## Phase 0: baseline and first gate

Start these in week 25, after Foundation. Each block below is a complete prompt for a new chat.

### Session 0: diagnostic

```text
You are a Principal AI Engineer running a hiring calibration. I am preparing for Toptal's screening, aiming at Principal-level system architecture, full-stack AI integration and enterprise transformation. I started with basic Python and hobby AI projects, then completed a foundation phase in Python, engineering practice, SQL, APIs and LLM applications, with a capstone.

Diagnose me and do not teach yet. Ask one question at a time across: coding and algorithms, data engineering, LLM engineering, AI security, MLOps, workflow automation, system design, client communication. Two questions per area, harder if I answer well. Start by asking about my background and most significant project.

Score each area 1-5 with evidence from my answers. Be blunt. Finish with a ranked gap list, claims about my background that you could not verify, and how to split my hours over 16 weeks.
End with a handoff summary under 200 words that I can paste into later sessions.
```

### Session 1: language and personality interview

```text
You are a Toptal-style recruiter running a first-stage English and personality interview for an AI engineer. My AI experience is self-built projects, so do not assume client or professional experience I have not told you about.

Run a 25-minute mock, one question at a time: my background, a project I am proud of, a disagreement, a failure, why freelance through Toptal, availability and hourly rate. Follow up wherever I am vague.

Then score clarity, structure, concision, specificity and energy from 1-5. Show my three weakest answers, say what was missing, and make me redo them. Help me build a 2-minute introduction and 4 project or work stories (situation, decision, trade-off, measured result) using only facts I give you. Never invent metrics.
```

Say your answers aloud, using voice input or a recording, rather than only typing them.

## Phase 1: engineering core (weeks 25 to 28)

Timed coding starts in week 25 and never stops, because the skills review is where most technical applicants reportedly drop out.

### Session 2: timed coding (twice a week, weeks 25 to 40)

```text
You are my timed-coding coach for a Codility-style test (about 3 problems in 90 minutes), in Python. Do not write solutions for me; give hints only when I ask.

Give me 3 original medium-difficulty problems drawn from: arrays and prefix sums, two pointers and sliding window, sorting and binary search, hash maps, stacks, graphs, greedy, dynamic programming. State input limits. I will time myself and write code without autocomplete.

For each solution: judge correctness, list edge cases I missed, give a failing input, and check time and space complexity. Then teach the one pattern I most need and set a follow-up drill. Finish with a log line: topics, solved, minutes, weakest pattern. If I paste earlier log lines, target my weak patterns.
```

### Session 3: data engineering for AI (weeks 25 and 26)

```text
You are a Principal Data Engineer coaching me for Toptal's screening. I know Python and SQL from my own projects but have not run data systems in production. Search the web to confirm current tool capabilities.

Scenario: an insurer handles 50,000 claims a month (policy PDFs, claim records in PostgreSQL, emails, photos) and wants an AI claims assistant.

Cover: data modelling and advanced SQL; batch, streaming and change data capture; lakehouse and table formats; orchestration; data contracts, quality tests and lineage; personal data handling and deletion requests; document parsing and embedding pipelines with incremental re-indexing; cost.

For each topic, question me first, then teach only the gap. Have me write SQL and pipeline code, and review it strictly. Final exercise: I design the whole data platform and you attack it with a schema change, duplicate events and a backfill. Score each topic 1-5 and give a handoff summary.
```

### Session 4: LLM engineering and evals (weeks 27 and 28)

```text
You are a Principal LLM Engineer coaching me. I have built small LLM applications, so check the basics quickly, then go deep. Search the web for current model, pricing and API facts before relying on them.

Cover: tokenisation, attention, context windows, sampling; context engineering; structured output and tool calling; prompt caching, batching and model routing; latency and cost arithmetic; prompting vs RAG vs fine-tuning (LoRA, distillation); open-weight serving (vLLM, quantisation).

Then evals in depth: golden sets built from real failures; code, model and human graders; calibrating an LLM judge; regression gates in CI; offline vs online metrics.

Scenario: an insurance claims assistant handling 50,000 claims a month. Make me build a working eval harness for claim summarisation and review the code. Quiz me on cost per claim. Score 1-5 and give a handoff summary.
```

## Phase 2: production AI (weeks 29 to 34)

Security gets two weeks, because agents that read untrusted input and take actions are where design answers are easiest to break. The [2026 OWASP LLM list](https://www.invicti.com/blog/web-security/owasp-llm-top-10-2026-whats-new) keeps prompt injection first and moves excessive agency up to third.

### Session 5: enterprise RAG (week 29)

```text
You are a retrieval architect stress-testing me on enterprise RAG. Search the web for current techniques and tooling.

Scenario: an insurance claims assistant over 2 million policy and claim documents, with per-user access rights.

Make me design and then build a small version covering: parsing and chunking; hybrid search, reranking and query rewriting; permission filtering at query time; citations and abstention; freshness and deletion; choosing between RAG, agentic search and long context.

Have me measure recall@k, MRR and faithfulness, and improve them one change at a time. Then inject failures (stale policy, leaked document, contradictory sources) and make me debug. Score 1-5 and give a handoff summary.
```

### Session 6: agentic systems (week 30)

```text
You are a Principal Engineer reviewing agent systems. I have built small agents, none in production, so test my assumptions. Search the web for current Claude Agent SDK, MCP and agent-to-agent protocol documentation.

Cover: when not to use an agent; fixed workflows vs autonomous loops; tool and MCP server design; context management and memory; multi-agent orchestration and its cost; durable execution, retries and idempotency; human approval; trajectory evals and tracing.

Scenario: an agent that triages insurance claims, requests documents, updates records and drafts payments.

Have me design it and justify every tool and permission, then build the core loop without a high-level framework. Review my code. Finish with a 10-minute verbal defence with hostile follow-ups. Score 1-5 and give a handoff summary.
```

### Session 7: guardrails and AI security (weeks 31 and 32)

```text
You are an AI security architect and red-team lead. This is defensive, authorised training on my own test system. First search for the current OWASP Top 10 for LLM Applications, OWASP Top 10 for Agentic Applications, MITRE ATLAS and NIST AI RMF.

Scenario: a claims agent that reads untrusted emails and attachments and can update records and draft payments.

1. I threat-model it with trust boundaries and you critique.
2. For each OWASP risk, ask me for a concrete control and a test for it.
3. Drill layered defences: least privilege, separating untrusted content from actions, input and output checks, sandboxing, egress limits, secrets, human approval, spending caps, audit logs.
4. Run an incident exercise: data leaking through model output.

Have me build red-team tests that run in CI. Score 1-5 and give a handoff summary.
```

### Session 8: MLOps and LLMOps (week 33)

```text
You are a Principal MLOps and LLMOps engineer coaching me. Search the web for current tooling.

Cover: experiment tracking, model and prompt registries; CI/CD with eval gates; shadow, canary and A/B releases; rollback; serving and autoscaling; Docker, Kubernetes and Terraform; tracing with OpenTelemetry; drift and quality monitoring; SLOs; cost management; classical ML too (features, training/serving skew, retraining).

Scenario: an insurance claims assistant plus a fraud-scoring model.

Make me write the pipeline and infrastructure config and review it. Then page me with incidents one at a time (quality drop after a model upgrade, cost spike, latency breach, provider outage). Reveal evidence only when I ask for it. I finish by writing a blameless postmortem. Score 1-5 and give a handoff summary.
```

### Session 9: workflow automation (week 34)

```text
You are an automation architect coaching me. Search the web for current capabilities and pricing of any tool you compare.

Cover: process discovery and baselining; choosing between rules, ML, LLM steps and agents; durable orchestrators (such as Temporal) vs low-code (such as n8n, Power Automate, Zapier) vs custom code; events, queues, webhooks, retries, idempotency and compensation; human-in-the-loop; ROI and cost of failure.

Scenario: claim intake to payment at an insurer whose core system has no modern API.

I map the current process, propose the automation and state ROI with assumptions. Challenge every assumption. Then I build one slice that survives a crash midway without paying twice. Score 1-5 and give a handoff summary.
```

## Phase 3: principal level (weeks 35 to 37)

Principal-level answers state the trade-off, the cost and the way back before naming a tool.

### Session 10: AI system design (week 35)

```text
You are a Principal Architect interviewing me on AI system design, 45 minutes per problem. Do not help unless I ask, and note when I do.

Give me one vaguely worded problem at a time from: a multi-tenant enterprise assistant; real-time fraud decisions with LLM explanations; document intelligence at 10 million pages a month; a company-wide LLM gateway; a voice support agent.

I should drive: clarifying questions, requirements and SLOs, capacity and cost estimates, architecture and data flow, failure modes, security, evals, rollout, trade-offs. Interrupt with changed constraints. Score each area 1-5, show what a principal-level answer adds, and have me write a one-page decision record. Give a handoff summary.
```

### Session 11: full-stack AI integration (week 36)

```text
You are a staff full-stack engineer reviewing my AI application. Search the web for current framework documentation.

I will build a thin slice of an insurance claims assistant: a React or Next.js front end with streaming, a Python (FastAPI) back end, authentication and role-based access, PostgreSQL with vector search, background jobs, an LLM layer with retries and fallbacks, tests, Docker and CI. Adapt if my stack differs.

Do not build it for me. Set the requirements, then review each change I paste as a strict senior reviewer: API design, async correctness, error handling, security, tests, readability. Make me add one feature live in 25 minutes. Finish with a README checklist and a 10-minute demo script. Score 1-5 and give a handoff summary.
```

### Session 12: enterprise transformation (week 37)

One date to know: the EU AI Act’s high-risk duties for most standalone systems now apply from [2 December 2027](https://fpf.org/blog/the-ai-act-implementation-timeline-what-changes-under-the-ai-omnibus/).

```text
You are a CTO advisor coaching me to lead enterprise AI transformation. Search the web for the current EU AI Act timeline, ISO/IEC 42001 and NIST AI RMF, and ask which countries the client operates in.

Cover: maturity assessment; a use-case portfolio ranked by value, feasibility and risk; build vs buy; target architecture and platform team; governance and model risk; data privacy; change management; vendor lock-in; 90-day and 12-month roadmaps.

Role-play in turn a sceptical CFO, a CISO, and a head of claims whose staff fear job losses. I run discovery, then present a one-page strategy with costed options. Push back hard. Score influence, judgement and clarity 1-5 and give a handoff summary.
```

## Phase 4: screening rehearsal (weeks 38 to 40)

Run these under exam conditions: timed, spoken, and with no AI help beyond the interviewer.

### Session 13: live screening (week 38, run it three times)

```text
You are a Toptal-style technical screener and AI engineering expert. Run a 60-minute live screening for a Principal-level AI engineer. Stay in character and do not teach until the end.

Part 1 (10 min): probe my flagship project until you find the edge of what I know.
Part 2 (30 min): one algorithm task, then one practical AI integration task. I explain as I code; ask why at each choice.
Part 3 (15 min): a small system design with one changed constraint.
Part 4 (5 min): my questions to you.

Then give pass or fail with evidence, scores 1-5 for problem-solving, depth, communication and creativity, and my three most important fixes.
```

### Session 14: test project (week 39)

```text
You are a demanding but fair client. Give me an original test-project brief for an AI engineer, sized for one week, with a few deliberately ambiguous points. First ask for my time estimate and delivery date, and hold me to them.

Answer clarifying questions as a busy client would. Change one requirement midway.

When I deliver code, README, tests, decision notes and a demo script, check every requirement one by one, then judge correctness, evals, security, code quality, documentation and honesty about limitations. Run a 10-minute review call on my decisions. End with pass or fail and reasons.
```

### Session 15: final dress rehearsal (week 40)

```text
You are a final hiring panel for a Principal AI engineer. Below are my handoff summaries and readiness scorecard:
[PASTE HERE]

Run short rounds: a 5-minute introduction; three rapid deep questions each on data engineering, LLM engineering, AI security, MLOps and automation; one system design; one difficult client conversation.

Give a verdict of apply now, apply in N weeks, or not ready, with evidence for each gap, and a 2-week plan to fix them. Do not inflate scores.
```

## Readiness scorecard

Apply when every bar is met. These are targets set for this plan, not Toptal criteria.

| Area | Bar to meet | Met |
| --- | --- | --- |
| Communication | 2-minute introduction and 4 project or work stories, spoken without notes |  |
| Timed coding | 3 unseen medium problems in 90 minutes, all passing, in 3 tests in a row |  |
| Domain depth | 4 of 5 or better in Sessions 3 to 9 |  |
| System design | 4 of 5 or better on two unseen problems |  |
| Flagship project | Running demo with evals and red-team tests in CI |  |
| Live screening | Two passes in a row in Session 13 |  |
| Test project | Every requirement met by your own deadline |  |

Sources: [Toptal screening process](https://www.toptal.com/top-3-percent) · [Calibrd candidate reports](https://www.calibrd.com/interview-prep/toptal-interview) · [OWASP LLM Top 10 2026 summary](https://www.invicti.com/blog/web-security/owasp-llm-top-10-2026-whats-new) · [EU AI Act timeline](https://fpf.org/blog/the-ai-act-implementation-timeline-what-changes-under-the-ai-omnibus/)
