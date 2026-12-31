---
name: prisma-contracts-pipeline
description: Prisma-first contract workflow — change data shapes/constraints in schema.prisma and regenerate zod schemas, OpenAPI, TS/Dart clients and message artifacts. Use when adding or changing models, fields, validation rules, API request/response shapes, or when validation logic appears duplicated.
---

# Prisma-first contracts

Pipeline and rules: `docs/01-PARADIGMS.md` §1 and `.claude/rules/contracts-zod.md`.

## Add or change a field
1. Edit `schema.prisma`; put constraints in `///` annotations (generator-specific syntax per ADR-001). PII → `/// @pii`.
2. `pnpm --filter db exec prisma migrate dev --name <change>` (use `--create-only` if RLS/SQL is needed; RLS goes in the same migration for new tables).
3. `pnpm codegen` → regenerates Prisma client, zod entities, OpenAPI, TS client, Dart client, ARB/Paraglide messages.
4. Compose contracts in `packages/contracts/src/<feature>.ts` using `.pick/.omit/.extend/.partial` on generated entities; add cross-field rules as named refinements.
5. Update controllers (DTO via `createZodDto`) and forms (Superforms with the same schema). Add message keys for new errors/labels.
6. `pnpm codegen:check`, then tests (unit refinements, API validation failure cases, form error display, RLS).

## Contract generator (ADR-001)
Evaluate `prisma-zod-generator` and `zod-prisma-types` for Prisma 7 + `prisma-client` generator + Zod 4 support. If neither is solid, write a small generator over Prisma's DMMF that emits entity schemas honouring `///` annotations. Whatever is chosen: deterministic output, no timestamps, formatted by Prettier, read-only for Claude.

## Anti-patterns
- Re-declaring `z.string().min(2).max(80)` in a form or DTO.
- Editing `generated/` or `openapi.json`.
- Returning Prisma rows straight from controllers (always serialise via a response schema).
- English error prose in schemas (use message keys).
