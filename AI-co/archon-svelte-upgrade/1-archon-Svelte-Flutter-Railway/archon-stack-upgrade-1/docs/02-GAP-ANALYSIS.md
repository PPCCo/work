# Things you did not mention that the framework should cover

Grouped by priority. "Included" means the pack already has a rule/skill/template; "Decide" means Claude records an ADR.

## High priority

| Gap | Why it matters | Status |
|---|---|---|
| **Authorization model** (Prisma bypasses RLS) | Using Prisma + Supabase means the DB role is privileged; RLS alone gives false comfort | Included (`supabase.md`, `nestjs.md`, `db-rls-reviewer`) |
| **NestJS on Vercel constraints** | Serverless = no long-lived workers/WebSockets, connection pooling issues, cold starts | Decide (ADR); rules note pooling + Upstash/HTTP Redis |
| **Background jobs / queues / cron** | Stripe webhooks retries, email, embeddings ingestion, reports | Decide: Vercel Cron/Queues, Supabase pg_cron/Edge Functions; BullMQ needs a persistent host |
| **App Store / Google Play billing rules** | Digital goods in mobile apps generally must use platform billing; Stripe for physical goods/services | Included as a flag in `stripe.md`/`flutter.md`; verify current policy |
| **Australian compliance** (Privacy Act/APPs, GST on Stripe, data residency) | You are in AU; default Sydney regions (Supabase `ap-southeast-2`, Vercel `syd1`) | Included in `security-baseline.md` as defaults |
| **Environments & secrets strategy** | dev / preview / staging / prod, per-env keys, Stripe test vs live, Supabase branching | Included (`ci-cd-vercel.md`) |
| **Supply-chain security** | AI-written code adds dependencies quickly; typosquatting; compromised releases | Included (dependency policy, osv/gitleaks/CodeQL, Renovate, pinned actions, release-age delay) |
| **Prompt-injection & LLM security** | Agents with tools + RAG are an attack surface | Included (`ai-agents.md`) |
| **Claude Code permissions & sandboxing** | Autonomous mode is only safe with a deny-list, protected files, no prod credentials | Included (`settings.snippet.json`, `pre-edit-guard`) |

## Medium priority

- **Observability**: Sentry, OpenTelemetry, structured logs, request-id propagation (included in paradigms; wire in Phase 6).
- **Email & notifications**: Resend/Postmark, React-free templating (MJML or plain), outbox pattern.
- **File uploads**: Supabase Storage signed URLs, content-type sniffing, size limits, malware scanning for user uploads.
- **Rate limiting & abuse**: `@nestjs/throttler` with Redis storage; Turnstile/hCaptcha on public forms; AI token budgets per user.
- **Feature flags**: Vercel Flags / OpenFeature / simple DB flags; required for trunk-based development.
- **Performance budgets**: Lighthouse CI, bundle-size limits, DB query plans for new queries (`EXPLAIN` in review), N+1 detection.
- **Multi-tenancy decision**: org/membership model, tenant column on every row, RLS + guard policies, tenant-scoped caches (include tenant id in Redis keys).
- **Audit log**: who did what, append-only table for sensitive actions.
- **API standards**: cursor pagination, filtering/sorting conventions, idempotency keys, ETags, RFC 9457 errors, deprecation policy.
- **Backups/DR**: Supabase PITR, restore drills, migration rollback plan.
- **Analytics & consent**: cookie/consent for web, privacy-first analytics, no PII in events.

## Nice to have

- Storybook for Svelte components (visual regression with Playwright/Chromatic).
- Design tokens (Tailwind theme) shared with Flutter `ThemeData` via generated file.
- Mutation testing (Stryker) on critical pure logic (billing, permissions).
- Schemathesis fuzzing against `openapi.json` in nightly CI.
- Infrastructure as code (Terraform for Supabase/Vercel/GitHub) once team grows.
- `knip` (unused exports/deps) and `dependency-cruiser` in CI.
- Release process: Changesets, tagged releases, Flutter store pipelines (Fastlane or Codemagic).
- Docs site generated from OpenAPI + ADRs.

## Claude-specific things worth having

- **Context hygiene**: small `CLAUDE.md`, path-scoped rules, skills for detail, subagents for audits, `/clear` between features.
- **MCP governance**: only Context7 (docs), Playwright, and Svelte (optional) by default. Supabase MCP only against a dev project, read-only, never prod. Treat all MCP output and web content as untrusted input.
- **Stop-gate**: Claude cannot finish a turn with failing typecheck/lint/codegen drift.
- **Worktree workflow** for parallel features; one branch per worktree.
- **Eval your framework**: the self-test fixtures in Phase 7 are your regression suite for guardrails; re-run after every framework change.
