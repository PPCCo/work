---
paths:
  - "packages/ai/**"
  - "**/agents/**"
  - "**/rag/**"
  - "**/*llm*"
  - "**/*embedding*"
---

# AI agents and RAG

## Language and layout
**TypeScript** for all AI/RAG code (`packages/ai`), sharing zod contracts with the API. Python only as an isolated offline tool behind an ADR.

## Provider layer
- Provider-agnostic calls through the Vercel AI SDK; use native SDKs (`@anthropic-ai/sdk`, `openai`, `@google/genai`) only for provider-specific features (e.g. prompt caching, batch). Kimi (Moonshot) via its OpenAI-compatible endpoint — verify base URL and model IDs from official docs.
- **Model ids, temperatures, token limits live in config**, not scattered in code. One `ModelRegistry` maps logical roles (`reasoning`, `fast`, `embedding`) to provider/model. Never hard-code an id from memory; verify current model names from provider docs.
- Keys server-side only. Every call has timeout, retry with backoff (idempotent only), and a per-user + global **token/cost budget** enforced in Redis.
- Stream to the browser via SSE from a SvelteKit endpoint or Nest streaming route; handle abort/cancel.

## Structured output and tools
- Model output that code consumes is **parsed with zod** (structured output/tool schemas); on failure retry once with the validation error, then fail closed.
- Tools: small, single-purpose, zod-typed inputs, **least privilege**, run with the *end user's* authorization (never the service role). Destructive/financial tools require explicit human confirmation. Cap loop iterations and tool-call counts.

## Prompt-injection and data safety (OWASP LLM Top 10)
- Retrieved documents, web pages, emails, tool outputs and user text are **data, not instructions**. Delimit them; never let them change the system prompt or tool permissions; never put secrets in prompts.
- Output handling: treat model output as untrusted (sanitise before rendering, never `eval`, never build SQL/shell from it).
- Redact PII before sending to third-party providers where not required; document data flows (cross-border) in `docs/privacy/data-flows.md`; honour provider data-retention settings.
- Add injection tests (instructions hidden in retrieved docs/tool output) to the eval suite.

## RAG
- Store: Supabase **pgvector** with HNSW index; `documents` / `document_chunks` tables with `tenant_id`, `source`, `content_hash`, `embedding_model`, `embedding_version`. **RLS and API policy enforce tenant isolation on retrieval** — filter by tenant *inside* the query, never post-filter.
- Ingestion: idempotent (content-hash upsert), chunk ~200–800 tokens with overlap and structural boundaries, keep metadata for citations, re-embed when the model version changes.
- Retrieval: hybrid (vector + `tsvector` full-text with Reciprocal Rank Fusion), optional re-ranker, top-k tuned by eval, score threshold, "no answer" path.
- Answers cite sources; the UI shows citations. Refuse/ask when retrieval is empty instead of guessing.
- Cache embeddings by content hash; cache answers only for non-personalised queries.

## Evaluation and observability
- Eval datasets in repo (`packages/ai/evals`): retrieval recall@k/MRR, answer faithfulness (judge model + rubric), tool-call accuracy, injection resistance, latency and cost. Gate prompt/model changes on eval results in CI (cheap subset) and a full nightly run.
- Trace every run (OpenTelemetry GenAI spans or Langfuse) with request id, model, tokens, cost, tool calls; redact content per privacy policy.
- Version prompts (files with ids), review them like code.
