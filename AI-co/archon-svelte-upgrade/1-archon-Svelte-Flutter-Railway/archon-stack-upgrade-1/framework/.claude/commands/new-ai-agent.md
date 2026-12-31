---
description: Add an AI agent / RAG feature (TypeScript) with tools, evals, budgets and injection defences
argument-hint: <agent purpose>
allowed-tools: Bash, Read, Edit, Write, Grep, Glob, Agent
---

Use the `ai-agents-rag` skill. Purpose: $ARGUMENTS

Deliver: model-registry entry (config, not hard-coded ids), zod-typed tools with least privilege, structured outputs parsed with zod, streaming endpoint, per-user budget in Redis, tenant-filtered retrieval (if RAG) with citations, tracing, an eval dataset + vitest eval suite (including prompt-injection cases), and a data-flow note for privacy. Run `security-reviewer` on the result.
