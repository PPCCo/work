---
name: code-mode-workflows
description: Patterns for using Claude Code's experimental Code Mode (JavaScript that orchestrates many tool calls) for bulk audits, mass edits, check matrices and fixture-driven self-tests, with fallbacks when Code Mode is off. Use when a task touches many files or needs many repeated tool calls.
---

# Code Mode workflows

Policy: `.claude/rules/code-mode.md`. Background: `docs/04-CODE-MODE.md`.

## Recipes
1. **Audit sweep**: glob files → run checker per file → aggregate by rule → return counts + top N findings with file:line.
2. **Bulk edit with proof**: dry-run (list planned edits + count) → apply → run lint/typecheck → return only failures → fix → re-run.
3. **Check matrix**: run lint, typecheck, unit, codegen drift, messages check in parallel; return a pass/fail table and the first failing excerpt for each failure.
4. **Fact gathering**: read many files/MCP resources; extract only the needed fields; return a compact table.
5. **Self-test**: for each fixture in `docs/framework/selftest-fixtures/`, feed it to the hook/lint/auditor and assert it is rejected; return a matrix `fixture | expected guard | caught?`.

## Output discipline
Return summaries (counts, grouped findings, first-N), never raw logs. Keep scripts deterministic and idempotent. Don't print secrets. Destructive or production-affecting actions stay out of Code Mode.

## If Code Mode is off
Write a reusable Node script under `scripts/`, run it with Bash and read the summarised output, or delegate the sweep to a subagent (e.g. `svelte-auditor`). Tell the user once that enabling Code Mode would reduce token usage.
