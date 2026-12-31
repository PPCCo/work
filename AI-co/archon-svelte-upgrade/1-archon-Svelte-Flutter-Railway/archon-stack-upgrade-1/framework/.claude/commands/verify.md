---
description: Run the full quality gate for the current changes and report only failures
allowed-tools: Bash, Read, Grep, Glob
---

Run the verification gate for what changed (`git status`/`git diff --name-only`). Prefer Code Mode to run the matrix and return a compact summary.

1. `node scripts/svelte-legacy-check.mjs --strict apps/web/src`
2. `node scripts/check-messages.mjs packages/i18n/messages`
3. `pnpm lint` and `pnpm typecheck` (or `check:web`, `check:api`, `check:mobile` for the touched areas)
4. `pnpm codegen:check`
5. Unit + API tests for touched packages; RLS tests if SQL/migrations changed; e2e for touched journeys
6. Security scan summary (gitleaks, `pnpm audit --prod`) if dependencies or config changed

Report: pass/fail per check, first 10 failures with file:line, and the next action. Fix failures and re-run until green unless blocked. $ARGUMENTS
