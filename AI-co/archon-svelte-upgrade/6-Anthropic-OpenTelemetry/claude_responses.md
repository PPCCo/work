I'll start with stage 1, the strategy and tool choices, checking current versions and licences first because your Claude Code can't search the web.

Stage 1 is below. Stage 2 will be the Claude Code prompt, the Archon files and the zip.

## Changes that would trip up Opus from memory
- **OpenTelemetry JS 3.0** shipped in November and needs Node 22.15 or later. I'd standardise on Node 24.
- **Sentry v11** no longer takes over your OpenTelemetry setup.
- **AI SDK 7** deprecates `generateObject` in favour of `generateText` with `Output.object`.
- **OpenAI's older transcription models**, including `whisper-1`, are reported to shut down on February 26, 2027.

## Observability and operations
| Need | Choice |
|---|---|
| Traces, metrics, logs | OTel SDK → your own Collector on Northflank → Grafana Cloud |
| Logging | Pino with redaction and trace IDs |
| Errors and crashes | Sentry SDKs for web, API and mobile, with OTel owning server traces |
| AI traces and prompt debugging | Phoenix, self-hosted |
| Job administration | pg-boss dashboard behind admin auth |
| Analytics and feature flags | PostHog free tier |
| Uptime and alerts | Grafana synthetic checks |

The free tiers have catches for a team of four:
- Grafana Cloud's free plan allows 3 users, so one person goes without a login or you pay for Pro (from $19/month plus usage).
- Sentry's free plan includes one user. I'd pay for Team (about $26/month). The free alternative is self-hosted GlitchTip, with thinner features and v11 compatibility to check.
- Langfuse is a good product, but its free cloud is limited to 2 users and self-hosting needs ClickHouse, Postgres, Redis and object storage. Phoenix is much lighter, under the source-available Elastic License 2.0.

## AI architecture
- **One internal AI package** on AI SDK 7, with a model registry, Zod outputs, timeouts, fallbacks and per-tenant cost caps. Model IDs live in one file and are checked against each provider's API.
- **Models:** Claude for note structuring, images and PDFs. A second provider for embeddings, stored in pgvector, which is already available on Northflank Postgres.
- **Speech-to-text:** Deepgram behind an adapter, for speaker labels on recordings.
- **Pipeline:** upload to a quarantine bucket in R2 → type, size and malware checks → pg-boss jobs for transcription, extraction, structuring and embedding → human review.
- **Notes:** every AI note starts as a draft, links each claim to its source text or audio timestamp, and is never auto-finalised.
- **Safety:** treat all uploaded content as untrusted (prompt injection), keep prompt and response text out of telemetry by default, and gate prompt changes with evals in Vitest.

## Archon additions (stage 2)
- **Working without WebSearch:** check versions with `npm view`, read installed type definitions, and fetch official docs by URL. Mobile Message, for one, publishes a full API reference for AI tools.
- **Hooks for hard rules:** block deprecated APIs, secrets, unpinned dependencies and destructive commands. Rules and skills guide Claude, while hooks enforce.
- **Skills:** pg-boss, Mobile Message, OTel, AI pipeline, speech-to-text, file intake and incident debugging.
- **Agents and commands:** security reviewer, AI evaluator, dependency auditor, and a `/verify-stack` check.
- **Test strategy:** unit, integration with real Postgres and Redis, contract tests for providers, Playwright, Maestro for mobile, and AI evals.
- **CI security:** gitleaks, OSV-Scanner, Semgrep, a release-age delay on new packages, and GitHub Actions pinned to commit SHAs (Trivy's action tags were hijacked in March 2026).
- **Fit with Archon:** Claude inventories your framework first, then merges rather than overwrites.

**Left out for now:** LangChain, a separate vector database, Temporal, an LLM proxy and self-hosted models. Each adds upkeep without a clear need yet.

**One question before stage 2: will the notes, audio or documents contain health or other highly sensitive personal data, and where are your users?** That affects which providers you can use, data residency, retention and consent. Reply with the answer and any tool swaps. If you just say "go", I'll design for health-grade data with users in Australia and the US.

---
---
---
---
notes, audio and documents may contain highly sensitive personal data. Users are based in Australia, data will remain in Australia, and sensitive notes and documents will be encrypted

---
---
---
---
I'll check which services can keep this data in Australia, because that changes some of my earlier picks, then build the prompt and files.

I've built `archon-upgrade.zip`, containing the Claude Code prompt (`PROMPT.md`), the Archon files, an updated strategy and dated source notes. Unzip it at your repo root and tell Claude Code: `Read archon-upgrade/PROMPT.md and run Phase 0.` It runs one phase per session and stops for your approval.

**Australian residency changed several of my earlier picks:**
- **Claude runs through Amazon Bedrock's Australian profiles**, because Anthropic stores commercial Claude data in the US. For the app, use a 5.5 model: 5.6 models are listed with global routing only from Sydney and Melbourne.
- **AWS S3 in Sydney replaces R2**, whose Oceania setting is best effort and not a guarantee.
- **Self-hosted GlitchTip replaces Sentry's hosted service**, which stores data in the US or Germany.
- **Deepgram uses its Sydney endpoint**, and each request should also opt out of model training.
- **Your own Postgres tables replace PostHog** for analytics and feature flags.

**Decide these before production:**
- **US developer access:** your team is in the US, so viewing production data is likely a cross-border disclosure under the Privacy Act. The kit defaults to no access; please get legal advice.
- **Claude Code:** keep production data out of it, since it processes outside Australia.
- **Limits of encryption:** Bedrock and Deepgram still see plaintext while processing, and search embeddings can't be encrypted and remain searchable.

**Testing:** the guard hook passed its 22 cases, the encryption pattern passed 4 tests, and both TypeScript patterns type-check. Nothing has run against live AWS, Deepgram, Mobile Message or Claude Code, and the CI template still needs real commit SHAs.

Also check which Hono version your projects use. Hono 5 came out in December, so Opus may write Hono 4 code from memory; the prompt tells it to check first and not upgrade as a side effect.

---
---
---
---
won't Amazon Bedrock be expensive? any other options?

---
---
---
---
Not for the models themselves. Claude on Bedrock has the same list price as Anthropic's API on global routing, and keeping it in Australia adds 10%. On-demand use has no monthly fee.

Australian-profile prices per million tokens (US$):

| Model | Input | Output |
|---|---|---|
| Haiku 5.5 | $0.11 | $0.55 |
| Sonnet 5.5 | $2.20 | $11.00 |

For example, take 1,000 recordings of 15 minutes a month, each using about 4,000 input and 1,000 output tokens (my assumption):

- **Haiku 5.5:** about $1 a month
- **Sonnet 5.5:** about $20 a month
- **Deepgram transcription:** roughly $65–100 a month for those 250 hours

So **transcription is likely to be your bigger bill**, not Bedrock. Haiku's price rises for prompts over 100K input tokens, so very long documents cost more.

Other options that can keep processing in Australia:

- **Amazon Nova Micro or Lite:** cheaper still, at $0.035/$0.14 and $0.06/$0.24 (check the Sydney rate). Worth testing for classification and routing.
- **gpt-oss-120b on Bedrock in Sydney:** listed at about $0.15 input and $0.62 output, so it's no cheaper than Haiku.
- **OpenAI or Google directly:** some models, including GPT 6 Luna and two Gemini Flash models, can now process in Australia. That means another vendor, and the kit's guard hook currently blocks their SDKs.
- **Self-hosting an open model:** you pay for a GPU even when it's idle, plus the upkeep. I wouldn't at your stage.

**My recommendation:** stay on Bedrock, use Haiku 5.5 by default, and move a task to Sonnet 5.5 only when your evals show Haiku isn't accurate enough. Cap spend per tenant and set an AWS budget alert. The kit already tells Claude to pick the cheapest model that passes the evals, so nothing in the zip needs to change.
