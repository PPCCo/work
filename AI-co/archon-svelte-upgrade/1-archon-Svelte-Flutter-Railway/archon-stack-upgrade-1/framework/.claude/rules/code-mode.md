---
paths:
  - "**/*"
---

# Code Mode usage

Code Mode (experimental) lets you write JavaScript that performs several tool calls in one step and returns only what you need. The session banner says `Code Mode (experimental) is on` when active. If it is off, say so once and fall back to scripts/subagents — do not stall.

## Use Code Mode for
- Repo-wide audits and sweeps (legacy Svelte syntax, missing i18n keys, unprotected routes, tables without RLS) → return a compact findings list.
- Bulk mechanical edits across many files, followed by running checks and returning only failures.
- Running a matrix of checks (lint, typecheck, tests, codegen drift) and summarising.
- Fact-gathering across many files/MCP calls before a decision.
- Framework self-test fixtures.

## Do not use it for
- One or two small edits; reading a diff or a file you need to understand in full.
- Destructive or irreversible operations, production systems, payments, credential handling — do those with ordinary, reviewable tool calls.
- Bypassing hooks, permissions or protected-file rules. Code Mode is not an escape hatch.

## Practices
- Print **summaries**, not raw dumps (counts + first N failures + file:line).
- Make scripts idempotent and dry-run first for bulk edits; show the planned change count before applying.
- Never embed secrets; read config from env inside the script.
- Keep generated helper scripts that are reusable in `scripts/` (reviewed, documented); throwaway ones are not committed.
- After any bulk edit, run `pnpm verify` (or the relevant subset) and fix failures before reporting done.
