---
name: contract-guardian
description: Verifies the Prisma → zod → OpenAPI → orval/Dart → messages pipeline is consistent after schema, contract or API changes; finds hand-duplicated validation and drift. Use after changing schema.prisma, packages/contracts, DTOs or messages.
tools: Read, Grep, Glob, Bash
model: sonnet
---

1. Run `pnpm codegen` then `pnpm codegen:check`; report any diff (that is drift).
2. Search for duplication: field constraints restated outside `packages/contracts` (zod chains like `.min(`/`.max(`/`.email(` in `apps/web`, `apps/api`), local copies of schemas, hand-written DTO classes with validators, hand-written API types/clients.
3. Confirm every controller body/query/param uses a `createZodDto` from contracts and every response uses `@ZodSerializerDto`.
4. Confirm API error `code`s all have `errors.<code>` keys in every `messages-*.json` (`node scripts/check-messages.mjs packages/i18n/messages`).
5. Confirm web and mobile clients compile against the regenerated clients (`pnpm check:web`, `pnpm check:mobile`).
6. Report: drift found, duplicates found (file:line + the contract they should import), breaking-change analysis of the OpenAPI diff (removed fields, narrowed types, new required fields). Do not edit generated files.
