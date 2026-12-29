# New majors that affect existing Archon standards (29 December 2026)

Apply to the framework and new projects. Do not upgrade existing applications as part of this task; provide a migration skill or checklist instead.

## Hono 5 (released 8 December 2026)

- ESM only. Node 22.12+.
- Runtime adapters moved to `@hono/*` packages. Node uses `@hono/node-server`.
- Signed cookies issued by Hono 4 no longer verify, so users are signed out on upgrade. Plan it.
- `c.req.json()` returns `unknown`; `c.req.query()` may be `undefined`. Validate with a schema.
- `app.mount()` becomes `mount()` from `hono/mount`; route path helpers come from `hono/route`.
- Some runtime behavior changes (for example `c.json(undefined)`, `onError` composition, wildcard matching) are not caught by types. Read the official v5 migration notes shipped or linked by the package, and rely on tests.
- Security: HEAD request denial of service on streaming routes, fixed in **5.0.5** and **4.13.28**. Require at least these.
- Hono 4 is reported to receive security fixes only until the end of April 2027.

## SvelteKit 3 (released 1 October 2026)

Requires Node 22.17, TypeScript 6+, Svelte 5.57.1, Vite 8.0.12, vite-plugin-svelte 7. Codemod: `npx sv migrate sveltekit-3`.

| Old | New |
|---|---|
| `svelte.config.js`, `kit.*` | options on the `sveltekit()` plugin in `vite.config.ts` |
| `$lib/x` | `#lib/x.js` through `package.json` `imports` |
| `$app/environment` | `$app/env` |
| `$app/stores` (removed) | `$app/state` |
| `$env/*` (deprecated) | `$app/env/private`, `$app/env/public`, declared in `src/env.ts` with `defineEnvVars` |
| `csrf.checkOrigin` | `csrf.trustedOrigins` (never `'*'`) |
| `error(status, {...})` | `error(status, 'message', extra)` |
| `invalidateAll` | `refreshAll` |
| `json()`, `text()` | `Response.json()`, `new Response()` |
| `src/params/*` | `src/params.ts` with `defineParams` |

Also:

- Behind Cloudflare and Northflank, set `paths.origin`.
- External redirects need the `external` option; prefer an allow-list.
- Server-only files are those with a `server` filename segment or inside a `server` directory.
- Cookies default to `path: '/'`.
- `adapter-node` does not load `.env` in production.
- Remote functions are still experimental. Do not make them a default.

## TypeScript

Stay on 6.0.x for now (see `versions.md`). Revisit 7.x when `typescript-eslint`, Expo and the Svelte tooling all declare support.

## Node

Hono 5, SvelteKit 3 and Expo SDK 58 all drop older Node releases. Pin Node 26 LTS in `.nvmrc`, `engines`, Dockerfiles and CI, and update them together.
