---
name: nestjs-api-module
description: Scaffold or modify a NestJS feature module (controller, service, policy, DTOs from zod contracts, Prisma access, tests, OpenAPI). Use when adding or changing API endpoints, guards, error handling or serialisation.
---

# NestJS feature module

Rules: `.claude/rules/nestjs.md`. Example: `templates/nestjs/profiles.example.ts` and `.spec.ts`.

## Checklist for each endpoint
1. Contract exists in `packages/contracts` (request + response); DTO = `createZodDto(contract)`.
2. Route is private by default; `@Public()` only with justification in a comment.
3. Policy method written first (who may do this, scoped to tenant); service calls it; controller stays thin.
4. Prisma access: explicit `select`, tenant/owner constraint in `where`, transaction for multi-step writes, cursor pagination for lists.
5. Errors: throw `DomainError(kind, code)`; never raw Prisma errors; code has an `errors.<code>` message key.
6. Throttle: default global; stricter decorator for auth/payment/AI/expensive routes.
7. OpenAPI decorators (`@ApiTags`, `@ApiOkResponse`) so orval/Dart clients are accurate; `pnpm codegen`.
8. Tests: unit (service + policy), API integration (success, validation, 401, other-tenant, replay).
9. Observability: log meaningful events with request id; no PII; metric/trace for new critical paths.
10. Run `pnpm check:api` and `security-reviewer` before done.

## Bootstrapping a new API app
Fastify/Express per ADR; global pipes/interceptors/filters/guards in `main.ts`/`app.module.ts`; zod-validated config; `PrismaService` with adapter-pg; Terminus health; helmet; CORS allow-list; versioning; `rawBody: true` only for the webhook route; OpenAPI emission script writing `openapi.json` deterministically.
