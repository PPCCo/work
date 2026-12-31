---
paths:
  - "**/*.prisma"
  - "**/prisma/**"
  - "packages/db/**"
  - "prisma.config.ts"
---

# Prisma 7 rules

Verify against current Prisma docs before changing generator/config patterns.

## Setup (Prisma 7 model)
- Generator is **`prisma-client`** (Rust-free, ESM) with a **required `output`** path inside the repo. **Never** use `provider = "prisma-client-js"` or import from `@prisma/client` for new code.
- Connection/datasource URLs and shadow DB live in **`prisma.config.ts`**, not in the schema datasource block.
- A **driver adapter** is required: `new PrismaClient({ adapter: new PrismaPg({ connectionString }) })` with `@prisma/adapter-pg`. Runtime uses the pooled (Supavisor/pgBouncer) URL; migrations use the direct URL.
- Client middleware (`$use`) is removed — use **client extensions** (e.g. tenant scoping, soft-delete, audit).
- Generated client is git-ignored or committed per ADR, but **never hand-edited**.

## Schema conventions
- Models PascalCase singular, fields camelCase, DB names snake_case via `@map` / `@@map`.
- Every model: `id`, `createdAt`, `updatedAt`. IDs are UUIDs (`@db.Uuid`), except user-linked tables whose id equals the Supabase `auth.users.id`.
- Money: integer minor units + `currency` (never `Float`; avoid `Decimal` unless required).
- Index every foreign key and every column used in `where`/`orderBy` on large tables. Unique constraints in the schema, not just in code.
- Enums for closed sets; otherwise lookup tables.
- Tenant-owned tables carry `organizationId` (or `ownerId`) — non-null, indexed.
- Do not store secrets or raw card data. PII columns are marked with a `/// @pii` annotation and never logged.
- `///` doc comments are **contract annotations** consumed by the contract generator (min/max/pattern/format). Keep them accurate; they become validation everywhere.
- `Unsupported("vector(1536)")` for pgvector columns; manage the vector index and extension in migration SQL.

## Migrations
- Dev: `prisma migrate dev`. CI/prod: `prisma migrate deploy` only. `db push` is for throwaway prototypes only.
- **Applied migrations are immutable** (hook blocks edits). Fix forward with a new migration.
- Destructive/breaking changes follow expand → backfill → contract across releases.
- RLS policies, grants, triggers, functions and extensions are written as **raw SQL inside Prisma migrations** (`--create-only`, then edit). Each new table's migration enables RLS in the same migration.
- Prisma Migrate owns the `public`/app schemas. Never alter Supabase-managed schemas (`auth`, `storage`, `realtime`); reference `auth.users.id` by value, create `profiles` via a trigger defined in migration SQL.

## Queries
- Always `select`/`omit` explicitly; never return entire rows containing sensitive columns.
- Avoid N+1 (use `include`/`select` relations or batch queries); add pagination to lists.
- No string-built SQL. `$queryRaw` tagged templates only; `$queryRawUnsafe` is banned.
- Wrap multi-step writes in `$transaction`. Handle `P2002` (unique) / `P2025` (not found) → domain errors.

## After any schema change
Run `pnpm codegen` and commit generated output, run `pnpm codegen:check`, run DB integration tests and pgTAP RLS tests.
