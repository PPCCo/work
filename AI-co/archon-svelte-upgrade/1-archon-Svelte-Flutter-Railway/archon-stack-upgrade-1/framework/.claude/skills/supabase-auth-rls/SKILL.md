---
name: supabase-auth-rls
description: Implement Supabase authentication (SvelteKit SSR, NestJS JWKS verification, Flutter) and Row Level Security with tests. Use when adding login/signup/OAuth, protecting routes, creating tables, writing policies, or configuring storage/realtime access.
---

# Supabase auth + RLS

Rules: `.claude/rules/supabase.md`, `.claude/rules/sveltekit.md`, `.claude/rules/nestjs.md`.

## Web (SvelteKit)
`hooks.server.ts`: create server client with `@supabase/ssr` cookie adapter; expose `locals.safeGetSession()` that validates via `getUser()` (or verified claims). Layout groups: `(public)` vs `(app)` (auth required, deny-by-default). OAuth with PKCE; redirect allow-list; sign-out clears cookies; MFA for admin roles.

## API (NestJS)
`AuthGuard` (global): extract bearer token → verify with `jose` + JWKS (cache keys), check `iss`, `aud`, `exp` → attach `AuthUser {id, email, role}`; membership/tenant resolved server-side from DB, never from client input.

## Mobile (Flutter)
`supabase_flutter` PKCE; secure storage; refresh handled by SDK; pass access token to the API client interceptor; handle token expiry/401 by re-auth.

## New table procedure
1. Prisma model (tenant column non-null + index).
2. Migration SQL: `enable row level security`, policies per `templates/prisma/rls-migration.example.sql`.
3. pgTAP tests in `supabase/tests/` (allowed, denied, anon, cross-tenant).
4. API policy + tests (Prisma bypasses RLS, so enforce here too).
5. `db-rls-reviewer` agent.

## Never
Service-role key outside the API server runtime; trust `user_metadata` in policies; unvalidated `getSession()` for authorization; public buckets for private data.
