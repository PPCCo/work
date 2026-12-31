---
paths:
  - ".github/**"
  - "vercel.json"
  - "turbo.json"
  - "**/.env.example"
---

# CI/CD, environments and Vercel

## Environments
`local` (Supabase CLI) → `preview` (per PR) → `staging` → `production`. Separate Supabase projects, Stripe accounts/modes, Redis instances, API keys per environment. Preview deployments use test-mode Stripe and non-production data only.

## GitHub Actions
- Workflow `permissions:` default to `contents: read`; elevate per job. **Pin third-party actions to full commit SHAs.** No `pull_request_target` with untrusted checkout. Secrets via environment-scoped GitHub secrets; OIDC where supported.
- Required jobs on every PR: install (`--frozen-lockfile`) → lint + typecheck (Turbo, cached) → unit → **codegen drift check** → API integration (Postgres) → RLS pgTAP → build → Playwright e2e (against preview or local stack) → Flutter analyze/test → security (gitleaks, OSV, CodeQL) → Lighthouse CI.
- Branch protection: required status checks, linear history, no force-push to main, CODEOWNERS for `supabase/`, `prisma/`, `.github/`, `packages/contracts/`.
- Migrations: `prisma migrate deploy` runs in the deploy pipeline against staging before production, with a backup/PITR check; never from a developer laptop to prod.

## Vercel
- Git integration for previews; promote the tested build to production. Regions pinned (default `syd1`). Env vars scoped per environment; no secrets in `vercel.json`.
- NestJS on Vercel: confirm the current supported pattern in Vercel docs; keep functions stateless; use pooled DB URL; long-running/WebSocket/queue workloads go to a persistent host (ADR).
- Set security headers and cache headers explicitly; use Vercel Cron only with authenticated endpoints.

## Dependencies
Renovate/Dependabot with grouped updates and a minimum release age before adoption; auto-merge only patch/minor of dev-tooling after green CI. `pnpm` with `--frozen-lockfile`; review install scripts of new packages.
