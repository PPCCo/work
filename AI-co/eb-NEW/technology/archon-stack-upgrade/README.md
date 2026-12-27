# Stack upgrade kit (researched 27 December 2026)

## How to use

1. Unzip into your framework repo so you have `upgrade-kit/MASTER_PROMPT.md` and `upgrade-kit/refs/`.
2. Commit the framework first, then work on a branch.
3. Optional, for Code Mode (experimental, interactive terminal only):
   `CLAUDE_CODE_EXPERIMENTAL_CODE_MODE=1 claude`
   A prompt or a project settings file cannot turn it on. Needs v2.1.323 or later.
4. Send: `Read upgrade-kit/MASTER_PROMPT.md and execute it.`
5. Claude stops after Phase 0 for your approval. After that, use one session per phase.

## What I changed in your plan

| Your plan | Change | Why |
|---|---|---|
| Node 22 | Node 26 LTS (fallback 24) | 22 reaches end of life in 2027 |
| SvelteKit (unversioned) | SvelteKit 3 | Shipped 1 Oct 2026. **Your existing Svelte standards need checking**, even though runes are unchanged |
| Cloudflare Pages | Cloudflare Workers | The adapter removed Pages support |
| Hono | Hono 5, ESM only | Shipped 8 Dec 2026 |
| Latest TypeScript | Pin TypeScript 6.x | Parts of the lint toolchain do not support 7 yet |
| BullMQ + ephemeral LRU Redis | pg-boss on Postgres | BullMQ needs `noeviction` and persistence, so the two conflict |
| Hono RPC and/or openapi-fetch | OpenAPI only | One contract, and Flutter can use it too |
| Public Railway API domain | Cloudflare Tunnel | A reachable origin bypasses WAF and lets `cf-connecting-ip` be forged |
| "Railway handles backups" | Enable schedules, add off-site dumps, test restores | Volume backup schedules are optional |
| "Pino is built into Hono" | Add Pino yourself | It is not built in |
| Apple secret handled automatically | Your code signs the JWT | Maximum lifetime is about six months |
| Free tiers | Free for experiments, paid Hobby for production | Free limits are too small to rely on |

## Added gaps

Authorization and tenant isolation, webhook verification, idempotency, file storage (R2),
bot protection on signup and reset (protects Resend's 100/day cap), US privacy and
accessibility duties, session-replay consent, dependency cooldown, staging, restore drills,
mobile store requirements.

## Open decision

You wrote "create mobile apps with ," and the word was missing. I assumed **Flutter**.
If you meant Expo / React Native, say so before Phase 4 and have `refs/05-mobile.md` replaced.

## Limits of this research

`refs/00-facts.md` marks each fact as primary or secondary source and lists what I did not
verify. Nothing here was compiled or run. Phase 0 exists to catch version conflicts.
