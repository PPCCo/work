---
description: Regenerate Prisma client, zod contracts, OpenAPI, TS/Dart clients and message artifacts; show the diff
allowed-tools: Bash, Read, Grep
---

1. `pnpm codegen` (never hand-edit generated output).
2. `git diff --stat` — summarise what changed and why (schema vs contract vs messages).
3. Run `contract-guardian` for duplication/drift and breaking-change analysis of the OpenAPI diff.
4. Run `pnpm check:web check:api check:mobile` to ensure consumers still compile; fix call sites (not generated files).
$ARGUMENTS
