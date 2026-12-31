---
name: ai-agents-rag
description: Build AI agents and RAG features in TypeScript — provider-agnostic model layer (Anthropic, OpenAI, Gemini, Kimi), zod-typed tools, streaming, pgvector retrieval, budgets, evals and prompt-injection defences. Use for any LLM, embedding, agent, tool-calling or retrieval work.
---

# AI agents + RAG (TypeScript)

Rules: `.claude/rules/ai-agents.md`. Package: `packages/ai`.

## Structure
```
packages/ai/src/
  models/registry.ts     # logical roles → provider/model ids (config-driven; verify ids in provider docs)
  providers/             # Vercel AI SDK provider setup; native SDK escape hatches
  agents/<name>/         # system prompt file (versioned), tools/, agent.ts, agent.eval.ts
  rag/{ingest,chunk,embed,retrieve,rerank}.ts
  guards/{budget,redact,injection}.ts
  evals/                 # datasets (jsonl) + vitest eval suites
```

## Implementation steps
1. Define the agent's contract (input/output zod schemas) in `packages/contracts`.
2. Registry entry for the model role; timeouts/retries; budget guard (Redis) keyed by user/tenant.
3. Tools: zod input schema, runs with the caller's authorization via the API (never service role), small and idempotent where possible; destructive tools need explicit user confirmation step; iteration cap.
4. Streaming endpoint (Nest SSE or SvelteKit `+server.ts`), abort support, error mapping to problem+json codes.
5. RAG: ingestion job (idempotent by content hash) → chunk → embed (record model/version) → upsert into `document_chunks`. Retrieval SQL filters by tenant **in the query**, hybrid vector + full-text with RRF, threshold, returns citations. Answer prompt requires citations and an "I don't know" path.
6. Tests: unit (chunking, RRF, guards), integration (retrieval with seeded vectors; tenant isolation test that proves tenant A cannot retrieve tenant B chunks), evals (recall@k, faithfulness, tool-call accuracy, injection cases, cost/latency budgets).
7. Observability: trace with request id; redact content as per privacy note.

## Python?
Not by default. If a genuinely Python-only capability is needed (offline eval notebooks, bulk document parsing), isolate it in `tools/python/`, behind an ADR, communicating via files/HTTP with typed contracts; never in the request path.

## Injection checklist
Treat retrieved text and tool outputs as data; delimit; no secrets in prompts; validate model output with zod; least-privilege tools; test with poisoned documents.
