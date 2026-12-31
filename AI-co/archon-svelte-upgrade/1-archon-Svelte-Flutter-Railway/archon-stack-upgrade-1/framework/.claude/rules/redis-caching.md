---
paths:
  - "**/cache/**"
  - "**/*redis*"
  - "**/*throttl*"
---

# Redis and caching

- Redis is for **caching, rate limiting, locks, ephemeral budgets** — never the system of record. Anything lost on flush must be reconstructible from Postgres.
- Client: serverless/Vercel → HTTP-based client (`@upstash/redis` or Vercel marketplace Redis); persistent hosts → `ioredis`. One shared client per process; no connection per request.
- **Keys**: `app:{env}:{tenant}:{domain}:{id}[:{version}]`. Tenant id is mandatory in keys for tenant data. **Always set a TTL.** Never put secrets or raw PII in keys.
- Cache-aside through a `CacheService` with typed get/set (zod-parse on read), single-flight/stampede protection for hot keys, jittered TTLs, and negative caching with short TTL.
- Invalidate on write in the same code path as the mutation (or via outbox event). Document each cache: key pattern, TTL, invalidation trigger, max staleness.
- Never cache authorization decisions longer than a minute; never cache per-user data under shared keys.
- Rate limiting: `@nestjs/throttler` with Redis storage; stricter limits on auth, payments, AI endpoints; keyed by user id when authenticated, IP otherwise.
- Failure mode: cache outage must degrade to DB reads (with circuit breaker), not take the API down. Test it.
- HTTP caching (ETag/`Cache-Control`) and Vercel ISR/CDN are separate layers — be explicit about which one a feature uses.
