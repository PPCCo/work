# Infrastructure

## Topology
Browser -> Cloudflare -> SvelteKit Worker -> Tunnel -> Hono API (Railway, US East)
Mobile  -> Cloudflare (api host)          -> Tunnel -> Hono API
API and worker -> Postgres, Redis over `*.railway.internal`

## Railway
- Services: api, worker, postgres, redis, cloudflared. All in one region (`us-east4`).
- Private networking is for runtime only; verify how pre-deploy migrations reach the database.
- Production on Hobby or higher. Free limits are for experiments.
- Separate staging and production environments with separate secrets.
- Enable volume backup schedules **and** a nightly encrypted `pg_dump` to R2. Run a restore
  drill before launch and on a schedule. State RPO and RTO in an ADR.
- Config as code; health check on `/readyz`; rollback procedure written down.
- Verify the Redis template's memory and eviction settings; set them explicitly.

## Docker
Multi-stage, pinned base image digest, non-root user, `pnpm deploy` or pruned production deps,
`NODE_ENV=production`, exec-form CMD so SIGTERM reaches Node, `.dockerignore` excludes env files.

## Cloudflare
- Wrangler config in the repo; preview deployments use staging, never production data.
- Full (strict) TLS. WAF free managed ruleset on.
- API JSON is normally not cached from headers alone: add an explicit Cache Rule (verify).
  Cache only anonymous, public GETs, with `s-maxage` and `stale-while-revalidate`; authenticated
  responses are `private, no-store`.
- R2 for uploads with presigned URLs, size and type limits, private by default.

## CI/CD
PR: install (frozen lockfile) -> gen drift -> format, lint, typecheck -> unit -> integration ->
build -> e2e on preview/staging -> security scans.
Main: deploy staging -> smoke -> manual approval -> production.
Make sure Railway auto-deploy waits for CI, or deploy from Actions instead.
