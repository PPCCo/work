## CONTEXT

I have a ClaudeCode framework with skills, agents, commands, rules, hooks, standards, patterns, scripts, templates, and workflows. The purpose of the framework is to use ClaudeCode to do full stack development in an automated and autonomous fashion.

I already hay skills and standards for redis, ci-cd, svelte-kit, flutter and stripe, so no need to create skills and standards for those technologies. So no need to add instruction for these technologies, unless they are relevant for the new technology stack I'm using.

I want you to act as a ClaudeCode Framework expert and write a prompt that would instruct my ClaudeCode to update my framework to add the new technologies given below. No need to create the files, but do add instructions to create any relevant rules, standards, skills, templates, etc with proper guardrails that would prevent Claude from using legacy or less secure code, and follow standards and industry best practices to generate the highest quality code. dI'll be using Sonnet 5.5, but WebSearch tools is not available in my ClaudeCode, so do generate files or the content which might require WebSearch to ensure latest data is used for implementation. The prompt should also instruct Claude to generate good automated tests (Unit tests, Integration tests, API tests, e2e tests, etc). I also want to use the framework to have good guardrails and testing.

Also instruct on the best strategy on development paradigms, for example, there should be a single source of truth for schemas and data validation, and a script would generate the openAPI spec schema, frontend validation, Typescript types, etc. Suggest other development paradigms and strategies that could be implemented at framework level that Claude follows to implement the app code.

Also instructs on security protocols, guardrails, rules, standards, skills, etc for the new technologies I'm adding, mentioned below. For example, some of the Claude often mixes legacy Svelte 3/4 syntax (export let, $:) with Svelte 5 Runes ($state, $props) and Claude frequently uses $effect to sync state instead of $derived, hurting performance. So proper guardrails can prevent these kind of inconsistencies and legacy code.

For example, some of the guardrails that can make Svelte work better:
- A short rules file: Svelte 5 runes only, no export let, no $:, no stores unless shared across components, derive with $derived, use $effect only for side effects (DOM, network, subscriptions)
- Run svelte-check and ESLint after every change so Claude self-corrects
- Add a Svelte auditor/autofixer that would audit and fix any Svelte related shortcomings and any idiom drifts
- Put 2-3 canonical example components in the repo for Claude to imitate

I gave you Svelte just as an example, I've already added these standards, rules, and protocols for Svelte, so no need to do it for Svelte.

## TECHNOLOGIES

The app would be globally accessible, with most audience in the US. Claude Code will handle all the implementation.

Note that I'm replacing these technologies:

- Replacing NestJS with Hono
- Replacing Supabase with Postgres
- Replacing Prisma with Drizzle
- Replacing Vercel with Cloudflare Pages (now unified under Cloudflare Workers)

Rest of the setup I'm considering is:

### Hono API + Separate SvelteKit Frontend + Cloudflare Pages

I'm considering to use this exact SvelteKit + Hono + Drizzle + Railway + Postgres + Co-located Redis stack:

#### Core Backend & Data

- Runtime & Framework: Node.js (v22 LTS) + Hono.
- API Layer: REST (Hono + @hono/* middleware + swagger + Zod) with end-to-end type safety and auto-generated schemas.
- ORM & Database: Drizzle ORM + PostgreSQL (hosted on Railway Postgres for all-in-one private networking).
- Rate Limiting & Cache: Co-located Redis container (separate service on Railway's private network) + ioredis + hono-rate-limiter with Redis storage. We will keep Redis ephemeral (putting anything critical in Postgres).
- RPC / Route-type sharing: Export Hono route types from the backend and consume them with Hono’s client so request/response shapes stay typed without maintaining a separate codegen step.
- Local dev & CORS: Run the frontend and Hono API side-by-side (e.g., Vite/SvelteKit proxy forwarding /api to your Hono port in dev, or explicit CORS middleware in production).
- Authentication: BetterAuth

#### REST API

For my REST API, I'm thinking of using Cloudflare + Railway + Hono + Drizzle + Zod + Co-located Redis because of it's following features:

- Hono is best for edge runtimes, multi-runtime apps, and tiny cold starts.
- Web-standard Request/Response (Fetch API); runs across Cloudflare Workers, Deno, Bun, and Node.js (via adapter).
- Ultra-lightweight, runs anywhere (Node, Bun, or edge if you ever change your mind), minimal boilerplate.
- Cloudflare Pages (now unified under Cloudflare Workers) is a slightly cheaper alternative to Vercel, all-in-one alternative that avoids Vercel's bandwidth and commercial-use limits as you scale.
- Official first-party SvelteKit adapter (@sveltejs/adapter-cloudflare), meaning SSR, streaming, and edge caching work out of the box.
- Free Tier & Commercial Use: Free ($0) allows commercial projects, unlimited sites, and unlimited static bandwidth.
- Global Edge Performance: Runs SSR on 300+ edge cities worldwide by default—great for a US + global audience.
- Dev Experience & Previews: Very strong Git integration and preview URLs, slightly more config (wrangler.toml) when using platform bindings.
- Cost at Scale: Predictable, dirt-cheap scaling ($5/mo Workers Paid plan includes 10M requests).

#### SvelteKit Frontend

Since you already have your backend API, auth, and database handled on Railway, keep your SvelteKit frontend lean so Claude Code can move fast without fighting complex state management:

#### Core UI & Styling

- Tailwind CSS (v4): Claude Code generates Tailwind faster and more accurately than custom CSS files.
- shadcn-svelte + Bits UI: Copy-pasteable, accessible components (modals, dropdowns, tables, forms) built specifically for Svelte 5 runes—Claude Code modifies the component code directly in your repo rather than fighting black-box library overrides.
- Lucide Svelte (@lucide/svelte): Clean, consistent icon set.

#### API Integration & Forms

- Typed API Client (openapi-fetch + openapi-typescript or graphql-request / urql): Automatically generates TypeScript types directly from your Fastify/Swagger or GraphQL schema so Claude Code gets immediate compile-time errors if a frontend query doesn't match your backend API.
- Superforms (sveltekit-superforms) + Zod: Pairs with your backend Zod schemas for instant client-side validation, loading states, and progressive enhancement on forms.
- TanStack Query (@tanstack/svelte-query): Optional, only needed if you have heavy client-side caching, infinite scroll, or optimistic UI updates; otherwise, SvelteKit's built-in load functions handle SSR data fetching cleanly.

#### Auth, Analytics & Observability

- BetterAuth Client (better-auth/svelte): Connects directly to the backend Better Auth endpoints and handles session cookies seamlessly across SvelteKit SSR hooks.server.ts and the browser. The main Auth Providers I want for my app are Google, Facebook, Twitter/X, Apple, Keycloak + custom SAML/OIDC.
- PostHog with BetterAuth (Free tier: 1M events/mo): Product analytics, feature flags, error tracking and session replays (way more actionable than basic pageview counters).
- Sentry (@sentry/sveltekit): Captures client-side browser crashes and SSR errors alongside your backend Sentry project.
- SvelteKit SEO (svelte-meta-tags): Clean management of OpenGraph tags, Twitter cards, canonical URLs, and dynamic sitemap.xml for global search discovery.

**Practical Watch-outs When Setting These Up**:

- Apple Sign-In: Apple requires generating a .p8 private key and rotating a JWT client secret every 6 months (Better Auth handles signing this automatically once you provide the key, team ID, and key ID).
- Twitter/X: X uses OAuth 2.0 with PKCE and does not return a user's email address unless you explicitly request elevated permissions in the X Developer Portal—make sure Claude Code configures a fallback email prompt or account-linking rule.
- Tenant Self-Service UI: If your B2B customers need to upload their own SAML metadata XML or OIDC discovery URLs, @better-auth/sso exposes authClient.sso.register(), so Claude Code can generate a clean "Configure Enterprise SSO" settings page in your SvelteKit app in minutes.

#### Email Provider - Resend

Resend provides 3,000 emails/mo (capped at 100/day), 3 custom domains, 1,000 marketing contacts. It has clean REST SDK, built-in React Email templates, instant DNS verification, and can be setup fastest with Claude Code.

**Practical Setup Tips and rules to add for ClaudeCode**:

- Pair with BullMQ on Redis container: Never send emails synchronously inside an HTTP request—have your API push email jobs into a BullMQ queue so transient provider hiccups or Resend's 100/day free cap can be retried cleanly without failing user signups.
- Easy migration path: Wrap email sender behind a tiny internal sendEmail({ to, subject, html }) service interface in your backend. That allows easy swap with another Email provider if needed without touching your Better Auth or business logic.
- Domain reputation: Set up a dedicated subdomain like https://yourdomain.com with SPF, DKIM, and DMARC records so transactional auth emails (password resets, magic links) never hurt your root domain's deliverability.

### Rate-limiting

A two-layer defense: use Cloudflare WAF Rate Limiting at the edge to drop volumetric floods and brute-force attacks before they ever reach Railway, and Hono + co-located Redis inside Railway for granular, user-level or API-key rate limiting.

**Layer 1**: Coarse Edge Protection (Cloudflare WAF) - To limit High-risk public endpoints (/api/auth/login, /api/auth/register, password resets) and global IP floods (e.g., > 100 requests per 10 seconds per IP). The Cloudflare Free Plan gives 1 unmetered WAF rate-limiting rule (IP-based, 10-second period).

**Layer 2**: Granular Application Limits (Hono + Co-Located Redis) - Use hono-rate-limiter paired with rate-limit-redis (using ioredis or node-redis over redis.railway.internal) inside our Hono app on Railway.

- What to limit: Authenticated user IDs, organization IDs, API keys, or expensive endpoints (e.g., AI search queries or heavy writes).
- With co-located Redis, checking a sliding-window counter over Railway's private network takes < 1ms with zero egress fees, letting us enforce strict per-user quotas without slowing down normal requests.
- Read the right IP header: When falling back to IP limiting inside Hono, always extract c.req.header('cf-connecting-ip') rather than x-forwarded-for, since Cloudflare sets cf-connecting-ip to the true client IP

### Infrastructure & Hosting

- Compute & Orchestration: Railway (US East us-east4 / Virginia) — keeps API, Redis, and Postgres on <1ms private networking (*.railway.internal) with zero cold starts on the $5/mo Hobby plan (starting with Free $0 per month Plan).
- Global Edge / CDN / DDoS: Cloudflare (Free plan) in front of your custom API domain—absorbs DDoS/bot floods at the edge before they ever hit your Railway container or burn your CPU/RAM.

### Crucial Pieces Often Missed

- Background Jobs & Webhooks: BullMQ (runs directly on your existing Redis instance—no extra infrastructure needed for async emails, retries, or scheduled tasks).
- Authentication: BetterAuth (open-source, TypeScript-native, plugs directly into Drizzle + Postgres + Redis sessions with zero per-MAU SaaS tax as you scale).
- Validation & Config: Zod (validates incoming payloads, query params, and .env variables at startup so Claude Code catches mismatches at compile time).
- Structured Logging & Error Tracking: Pino (built into hono, ultra-low overhead JSON logs) + Sentry (free tier for stack traces and alerting).
- CI/CD & Packaging: Multi-stage Docker build + GitHub Actions (runs typecheck/tests before Railway auto-deploys).
Would you like me to generate a single master prompt for Claude Code to scaffold this exact repository, Docker setup, and Railway configuration from scratch?

### Other considerations

With a mostly US/worldwide audience and Claude Code handling the implementation, I'll do:

- Railway (US East/West) with a co-located Redis container alongside my API
- Database on Railway Postgres (US East us-east-1).

**Why Co-locating Redis on Railway**:

- Railway looks like the cleanest, fastest-moving platform for a solo builder using Claude Code.
- Zero command limits (Crucial for rate limiting): If a bot or scraper hits your API with 100,000 requests in an hour, a co-located Redis container absorbs it for pennies of RAM (~25–40 MB) instead of blowing past Upstash's 500K/month free command cap or racking up per-request charges.
- Sub-millisecond private networking: On Railway, your API container and Redis container sit in the same project on a private internal network (redis.railway.internal), giving you <0.5 ms latency with zero public egress fees.
- One-command setup for Claude Code: You don't have to juggle a separate Upstash account, dashboard, or TLS connection strings. Claude Code can provision the Redis service via railway add --database redis and wire REDIS_URL directly into your app.
- Easy horizontal scaling later: Even though the Redis container lives in the same Railway project, it runs as its own separate service—not hardcoded to localhost inside your API container—so when you scale your API from 1 replica to 5 replicas later, every API instance still shares that exact same Redis state.

**How the Co-Located Redis Container will be configured**:

To avoid any data loss or surprise billing as you grow:

- Run it as a separate service in the same Railway project (not inside the same Dockerfile via supervisord), so redeploying your API never restarts or wipes Redis.
- Set a memory cap in Redis config (e.g., maxmemory 128mb and maxmemory-policy allkeys-lru) so cached items automatically evict instead of ever causing an Out-Of-Memory crash.
- Upgrade path: If my app takes off and I eventually need multi-region active-active caching across both the US and Europe/Asia, I can swap the REDIS_URL environment variable to a global managed Redis later with zero code changes.

## Benefits of Cloudflare + Railway + Hono + Drizzle + zod + Co-located Redis

Combining Cloudflare + Railway + Hono + Drizzle + Zod + Co-located Redis gives you a low-latency, low-RAM, end-to-end type-safe architecture that avoids serverless cold starts and per-request pricing spikes.
Here is how each layer contributes to the overall system:

**Sub-Millisecond Caching & Rate Limiting (Co-located Redis + Railway)**:

- Zero Network Hop Latency: Running Redis inside the same Railway project over Railway's private network (redis.railway.internal) drops cache and rate-limit lookups to sub-millisecond speeds, avoiding the TLS handshake overhead of external serverless Redis services.
- No Egress or Per-Command Fees: Because traffic stays inside Railway's private network, you avoid public bandwidth charges and pay a flat, predictable resource rate rather than per-command pricing during traffic spikes.
- Persistent State: Unlike serverless functions that spin down and lose in-memory state, a long-running Railway container maintains persistent connection pools to both Postgres and Redis.

**Minimal Memory Footprint & High Throughput (Hono + Drizzle)**:

- Ultra-Low RAM Usage: Hono and Drizzle have virtually zero runtime overhead compared to heavier frameworks (like NestJS) or binary-heavy ORMs (like Prisma). You can comfortably run this stack on a 512MB Railway container with plenty of headroom.
- Instant Startup & No Cold Starts: Because Hono is lightweight and Drizzle compiles down to thin SQL wrappers, deployments and auto-scaling events happen in seconds.
- SQL-Like Control: Drizzle maps closely to raw SQL, preventing hidden N+1 queries and making query optimization straightforward as your database grows.

**Single Source of Truth for Types & Validation (Drizzle + Zod + Hono)**:

- Schema-to-API Continuity: Using drizzle-zod paired with @hono/zod-openapi, you can derive validation schemas directly from your database tables, validate incoming requests in Hono, and auto-generate OpenAPI documentation without duplicating type definitions.
- End-to-End Type Safety: Hono’s RPC client (hc) or generated OpenAPI clients (openapi-fetch) let your frontend consume your API with full TypeScript autocomplete and zero runtime client bloat.
- High AI Code-Gen Reliability: Hono, Drizzle, and Zod rely on clean, explicit TypeScript patterns without complex decorators or reflection magic, making it much easier for AI coding tools to generate bug-free routes and migrations.

**Global Edge Protection & Caching (Cloudflare)**:

- DDoS & Bot Mitigation at the Edge: Placing Cloudflare in front of Railway absorbs malicious traffic, bot scraping, and Layer 7 attacks before they ever consume CPU or RAM on your container.
- Edge Caching for Public Endpoints: Standard REST responses from Hono can be cached at Cloudflare's global edge nodes using Cache-Control headers, serving international users (from the US to Australia) instantaneously while offloading read traffic from Railway.
- Zero-Egress Static Assets: If you host your frontend on Cloudflare Pages or serve static media from R2 alongside your API, you eliminate bandwidth bottlenecks.

**Trade-offs to Keep in Mind**

- Single-Region Compute: Unless you deploy multiple Railway regions behind a load balancer, write requests and cache misses will still travel to your primary Railway region (e.g., US-West or US-East).
- Self-Managed Redis Backups: With a co-located Redis container on Railway, you are responsible for configuring persistence (AOF/RDB) or treating it strictly as an ephemeral cache/rate-limit store.

To solve "Single-Region Compute" and "Self-Managed Redis Backups", I would treat the co-located Redis strictly as an ephemeral cache (eliminating backup headaches), and solve multi-region reads using Cloudflare's Edge rather than migrating platforms. Until we get heavy real-time writes globally, moving to a multi-region compute platform adds massive distributed database complexity that rarely pays off early on.

1. Solving "Single-Region Compute"

For a global audience, 90%+ of traffic is typically read requests. The global latency can be solved without multi-region servers by:

- Pushing Reads to Cloudflare's Edge: Configure Hono to return Cache-Control headers (s-maxage=60, stale-while-revalidate=300) on public or semi-static GET endpoints. Cloudflare will serve those responses directly from its 300+ global edge nodes (including Sydney, London, and US cities) in under 20ms, bypassing Railway entirely.
- Host Your Frontend on Cloudflare Pages / Workers: Deploy your SvelteKit frontend to Cloudflare so HTML, assets, and edge-cached loader fetches execute right next to the user.
- Locate Railway Near Your Primary Database & Audience: Deploy your Railway API and Postgres in US-East (Virginia) or US-West (Oregon). A single write request from Sydney or Europe to the US takes ~150–200ms—completely imperceptible for form submissions, checkouts, or profile updates.

2. Solving "Self-Managed Redis Backups"

The "Self-Managed Redis Backups" problem can be easily prevented by keeping ephemeral data separate from durable data:

- Treat Co-Located Redis as Ephemeral: Use your Railway Redis instance strictly for rate limiting, short-lived API caches, and temporary session lookups. If the container restarts and wipes memory, your app simply experiences a brief cache miss and rebuilds it from Postgres.
- Move Durable Jobs/State to Postgres: Anything you cannot afford to lose (scheduled jobs, webhooks, user balances, long-lived tokens) should live in PostgreSQL, where Railway handles automated volume snapshots and backups. If you need a job queue, use a Postgres-backed queue like pg-boss instead of BullMQ + Redis.
- If durable Redis is needed, we can swap the co-located container for Upstash Redis. That trades ~5–15ms of network latency for automatic replication, multi-region read replicas, and zero maintenance.

## IMPORTANT

- The above are just random ideas and the technology stack that I'm considering. I'm expecting you to act like a Claude expert and Principle Engineer, and come up with the best ideas and instructions. Let me know anything I might have missed, and add to the prompt.
- The prompt should also instruct my Claude to use "Code Mode" for this enhancement, and for the development of the apps with these technologies.
- Wherever you see an opportunity to improve the setup buy adding or changing a tool or technology, or if you see any gaps or flaws in my setup, then feel free to fix and alter my setup.
- No need to generate the actual files, my ClaudeCode should be able to do that. What is important is to add in the prompt all the considerations (rules, standards, guardrails) that my ClaudeCode should take care of for each of the above technologies.
- I'll be using Sonnet 5.5, but WebSearch tools is not available in my ClaudeCode, so do generate files or the content which might require WebSearch to ensure latest data is used for implementation. If you do generate some files, then generate a zip file with the prompt and any files you create.

---

## Claude Response

I'll check the current versions and docs for your stack first, since your Claude Code can't, then package the prompt and reference files as a zip.

Packaging is done and the zip passed its integrity check; I'm sending it to you now.

I've put the master prompt, six reference files and a README into `stack-upgrade-kit.zip`. Unzip it into your framework repo and tell Claude Code: `Read upgrade-kit/MASTER_PROMPT.md and execute it.` It stops after an audit for your approval.

**Fix these in your plan first:**
- **Your Svelte setup may be out of date.** SvelteKit 3 moves config into Vite, replaces `$lib` with `#lib` and removes `$app/stores`, and its Cloudflare adapter has dropped Pages, so you'd deploy to Workers.
- **BullMQ and your Redis settings conflict.** BullMQ needs `noeviction` and persistence, while you planned an evicting, disposable cache. I switched jobs to pg-boss on Postgres.
- **A public Railway URL bypasses Cloudflare.** Attackers could skip your WAF and fake `cf-connecting-ip`, so the API sits behind a Cloudflare Tunnel.
- **Better Auth doesn't sign the Apple secret for you.** Your code has to generate it from the `.p8` key.
- **Hono 5 came out this month.** The audit tests it against your other libraries before anything relies on it.

**Code Mode** is experimental and works only in an interactive terminal. The prompt can't switch it on, so start Claude Code with `CLAUDE_CODE_EXPERIMENTAL_CODE_MODE=1`.

**Limits:** nothing in the kit has been compiled or run. Some facts come from third-party sources, and some libraries and platform behaviour I didn't research at all. `refs/00-facts.md` grades the main facts and lists the gaps.

Sources:
- [Node.js release schedule](https://nodejs.org/en/blog/announcements/evolving-the-nodejs-release-schedule)
- [SvelteKit and Svelte, November and December 2026](https://svelte.dev/blog/whats-new-in-svelte-december-2026)
- [SvelteKit 3 breaking changes](https://blog.openreplay.com/sveltekit-3-new-features/)
- [Hono 5.0.0 release notes](https://starstruk.ai/repository/honojs/hono/release/v5.0.0)
- [BullMQ going to production](https://docs.bullmq.io/guide/going-to-production)
- [Better Auth OAuth](https://better-auth.com/docs/concepts/oauth) and [Apple sign-in](https://better-auth.com/docs/authentication/apple)
- [Better Auth advisories](https://www.ox.security/ox-radar/npm/better-auth/)
- [Claude Code Code Mode](https://code.claude.com/docs/en/code-mode)
- [Drizzle v1 upgrade](https://orm.drizzle.team/docs/upgrade-v1)
- [Cloudflare free WAF limits](https://www.amariq.com/blogs/cloudflare-waf-free-plan-what-you-get-and-what-you-do-not)
- [Resend pricing](https://resend.com/pricing)