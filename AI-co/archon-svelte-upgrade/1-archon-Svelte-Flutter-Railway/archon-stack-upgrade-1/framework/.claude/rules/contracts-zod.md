---
paths:
  - "packages/contracts/**"
  - "packages/*/generated/**"
  - "**/*.schema.ts"
  - "orval.config.*"
---

# Contracts, zod and codegen

- Prisma is the source of truth for data shape. Entity schemas in `packages/contracts/generated/` are **generated and read-only**. Change `schema.prisma` (or its `///` annotations) and run `pnpm codegen`.
- Hand-written contract files in `packages/contracts/src/` **compose** generated entities (`.pick`, `.omit`, `.extend`, `.partial`) into request/response shapes. They must not restate field types or constraints that exist in the entity.
- Cross-field and business rules are **named refinements** in `refinements.ts`, reused by API and forms.
- Zod 4 API only (`z.email()`, `z.uuid()`, `z.url()` top-level formats, `z.treeifyError`, `.meta()` for OpenAPI ids). Do not use removed/deprecated Zod 3 patterns (`z.string().email()` chains are deprecated in v4; `.nonempty()`, `.strict()`/`.passthrough()` → `z.strictObject` / `z.looseObject`). Verify against the installed Zod version.
- Schemas are `strict` at trust boundaries (reject unknown keys on input); response schemas strip unknown keys.
- Error messages in schemas are **message keys** (e.g. `{ error: 'validation.name.too_short' }`), not English prose.
- `orval` config: generate TS client + zod schemas from `openapi.json` into a generated, read-only directory; mutator uses the shared fetch wrapper (adds auth, request id, problem+json parsing). Dart client generated from the same `openapi.json` by a pinned generator.
- `pnpm codegen` is deterministic (stable ordering, no timestamps). `pnpm codegen:check` fails on drift. Never commit hand edits to generated output; the PreToolUse hook blocks them.
- Branded types for ids/currency at the contract layer; money is integer minor units.
- Breaking contract change ⇒ new API version or additive-only evolution; document in the PR.
