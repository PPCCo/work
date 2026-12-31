# Verified versions and facts (snapshot 2026-12-31)

Source of truth at implementation time, in this order: (1) the version already in the
project lockfile, (2) the installed package's `.d.ts` files, (3) these references,
(4) model memory (lowest; treat as possibly stale).

| Package | Latest on npm | Node | Note |
|---|---|---|---|
| pg-boss | 12.44.0 | >=22.12 | ESM; named export `PgBoss` |
| resend | 6.51.3 | >=20 | |
| expo-server-sdk | 8.1.0 | >=22.12 | ESM |
| twilio | 6.4.1 | >=20 | install only when needed |
| hono | 5.0.7 | >=22.12 | **v5 (8 Dec 2026) is breaking** |
| drizzle-orm | 0.45.4 | | 1.0 is still pre-release |
| zod | 4.6.7 | | |

The reference templates were typechecked (strict) and integration-tested on Node 22 and
PostgreSQL 16 with pg-boss 12, drizzle-orm 0.45, hono 5, resend 6, zod 4.

Rules:
- Use exact versions; choose releases at least 14 days old (supply-chain safety). Several
  packages above published within the last 14 days, so check `npm view <pkg> time`.
- Do not upgrade Hono or Drizzle as part of notification work. Follow the installed major.
  Hono 5: ESM only, runtime adapters moved to `@hono/*`, `c.req.json()` returns `unknown`,
  signed cookies from v4 no longer verify (users get logged out). Upgrade is a separate task.
- Mobile apps: add Expo packages with `npx expo install`, not by npm version number.
