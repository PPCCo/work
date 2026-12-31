---
paths:
  - "supabase/**"
  - "**/migrations/**"
  - "**/*.sql"
  - "**/hooks.server.ts"
  - "**/auth/**"
---

# Supabase rules

## Keys and clients
- **Service-role key**: server runtime of the API only. Never in the web bundle, `PUBLIC_*`, Flutter, logs, or committed files. Browser/mobile use the publishable (anon) key plus the user's session.
- Server-side session validation uses `getUser()` or verified JWT claims — not an unvalidated cookie session.
- Prefer asymmetric JWT signing keys; verify in NestJS via JWKS (`jose`).

## Row Level Security (defence in depth)
- **RLS enabled on every table in an exposed schema, in the same migration that creates it.** No table ships without it. Default deny; add the minimum policies.
- Policies are explicit about role: `to authenticated` / `to anon`. Wrap function calls as `(select auth.uid())` for per-statement evaluation (performance).
- Never base a policy on user-editable claims (`user_metadata`); use `app_metadata` or membership tables.
- Views: `with (security_invoker = true)`. Functions: default `security invoker`; if `security definer` is unavoidable, `set search_path = ''`, schema-qualify everything, restrict `execute` grants, and document why.
- Storage: buckets private by default; policies on `storage.objects` scoped by owner/tenant path; serve via signed URLs with short expiry; validate MIME type and size.
- Realtime: use authorization on channels; never broadcast sensitive rows.
- Every policy has pgTAP tests: allowed actor, denied actor, anonymous, cross-tenant. Run with `supabase test db`.

## Authorization split
Primary authorization = NestJS policy layer (Prisma bypasses RLS). RLS protects anything that reaches Postgres via Supabase APIs/Realtime/Storage and acts as a backstop. Do not rely on one without the other.

## Local dev and environments
- `supabase start` for local; seed with a deterministic seed script; never point tests at a shared/prod project.
- Separate projects per environment; preview branches where available. Default region: `ap-southeast-2` (Sydney) unless an ADR says otherwise.
- Supabase MCP (if used): dev project only, read-only, never production data.

## Auth flows
- Email + OAuth with PKCE; enforce email confirmation, password policy, leaked-password protection, MFA for admin roles. Rate limit auth endpoints. Redirect URLs allow-listed.
