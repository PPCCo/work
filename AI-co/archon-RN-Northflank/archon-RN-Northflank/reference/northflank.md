# Northflank reference

Checked on 29 December 2026 against `@northflank/cli` 0.17.0 help output and the official `northflank/skills` repository. API request bodies must still be verified before you write them into templates.

## CLI behavior that affects automation

- Binaries: `nf` and `northflank` are the same program.
- Install pinned: `pnpm add -g @northflank/cli@0.17.0`.
- `northflank login` opens a browser. A human runs it. Non-interactive CI login uses `--token-login` with `-t <token>` and `-n <name>`, from a masked secret on an ephemeral runner.
- `NF_API_TOKEN` / `NORTHFLANK_API_TOKEN` in the environment override the saved login.
- The CLI **prompts when an ID is missing**, which hangs an agent. Always pass `--projectId` and the resource ID.
- Use `-o json` and `--quiet`, then filter to the needed fields.
- Repo defaults live in `northflank.yaml` (`context: team, project, service, job, addon`). No credentials in it. Delete commands ignore these defaults.
- Saved logins are in `~/.northflank/config.json`. Agents must never read it.
- `northflank exec service --cmd` silently drops output without a TTY. On Linux wrap it: `script -qfc '<command>' /dev/null`.
- `get service logs --tail` never exits. Use `--lineLimit` with `--duration` or `--startTime`.
- A rollout status of `COMPLETED` does not prove the app is healthy. Check health and call the endpoint.
- A live source revision does not prove a specific rebuild of that commit is deployed. Compare deployment and build identifiers.

## Data-loss and leak hazards

- `patch`/`update` **replaces whole maps and arrays**: `secrets.variables`, `secrets.files`, `runtimeEnvironment`, `runtimeFiles`, `ports`. Sending one key deletes the rest.
- Unknown body keys are ignored and the call still succeeds. Read back after every write.
- Secret reads without permission return asterisks. Writing them back stores literal asterisks.
- Running a template changes real resources. The default `updateMode: put` replaces a resource's configuration, and omitted fields can reset. The platform's dry run does not preview replacements.
- GitOps plus "run automatically" executes a template on every change. Keep it off for production.
- Addon storage and replicas can only increase.
- Never put secrets in templates. Set argument overrides in Northflank settings, not in committed files.
- These print secrets and are blocked for agents: `get secret`, `get secret-details`, `get addon credentials`, `get service|job runtime-environment[-details]`, `get service|job build-arguments` and `build-argument-details`. For key names only, a wrapper may run one and emit names, never values or raw errors containing them.

## Skills to build

One shared wrapper library that: requires explicit IDs, checks the context (`get auth`), outputs compact filtered JSON, redacts secrets, sets timeouts, records an action log, and refuses anything not allow-listed.

| Skill | Purpose | Main commands |
|---|---|---|
| nf-status | read-only health | `get service`, `get service deployment`, `get service health`, `get service ports`, `get addon`, `list services` |
| nf-logs | bounded diagnostics | `get service logs`, `get service build-logs`, `get addon logs`, `get service metrics` |
| nf-deploy | release a tested commit | `run release-flow`, `get release-flow-run`, `start service build`, `get service build` |
| nf-db | backups and migrations | `backup addon`, `get addon backups`, `start job run`, `get job run` |
| nf-config | plan and apply config or secrets | read, merge, diff key names, confirm, write, read back |
| nf-provision | new project from templates | `get template`, list what will be created or replaced, confirm, `run template` |

- Read-only skills may trigger automatically. Set `disable-model-invocation: true` on skills that deploy, write or provision, so a person starts them; verify the field works in the installed Claude Code version. An autonomous workflow may deploy to **staging** only through the gated CI pipeline.
- There is no delete skill. Deletion is done by a person.
- Read-only skills use a read-only role where possible.

## Deployment model

1. GitHub Actions runs all gates.
2. A Northflank **release flow** per pipeline stage does: backup (production), build or promote, migration job, deploy. Disable automatic deploy-on-push so untested commits cannot ship.
3. Verify health and smoke tests. Roll back to the previous known-good deployment on failure.
4. Promote the same image from staging to production where possible.

Migrations run as a job, never at app startup, and follow expand/migrate/contract so the old version keeps working. Rolling back code does not roll back schema.

## Runtime standards

- Services listen on `0.0.0.0` and `PORT`. Public port only for web and API.
- Service-to-service calls (SvelteKit SSR to Hono) use private networking: `<service>:<port>`. Public and VPC flags off for internal ports. Port names are at most 8 characters and start with a letter.
- Postgres and Redis: TLS on, no public exposure, credentials delivered by a secret group linked to the addon.
- Secret groups: restrict to named services or environments. Restriction **disabled** means every service receives the values. Workloads need a restart to pick up changes.
- Secrets are runtime variables. Do not pass them as build arguments.
- Probes: startup, readiness, liveness. Liveness is shallow and must not depend on Postgres or Redis; readiness may.
- Handle `SIGTERM`: stop accepting, close SSE streams so clients reconnect, drain, close pools.
- Backup schedules for stateful addons, and a restore test. A backup never restored is unproven.
- At least two instances for production web and API when availability matters; then SSE fan-out goes through Redis, not process memory.
- Log structured JSON with request IDs, no secrets or personal data. Alerts on restarts, error rate, latency and storage.
- Use `northflank get addon types` and `list plans` for current database versions and plans instead of writing them from memory.

## Access control

- API tokens inherit permissions from an RBAC role. Create separate least-privilege roles for agent read-only, staging deploy and production deploy. No organization-wide tokens for agents.
- Rotate and revoke tokens; require MFA/SSO for people.

## Cloudflare in front of Northflank

- Add the CNAME with the proxy **off**, verify the subdomain and let the first certificate issue, then turn the proxy on. Northflank documents a security rule, or a wildcard certificate, so renewals are not blocked.
- Use SSL mode Full (strict). Northflank's CDN stays off for DCV-based certificates; avoid stacking two CDNs.
- **Close the bypass.** Public ports also get a Northflank hostname that skips Cloudflare WAF and rate limits. Restrict the port with an IP policy for Cloudflare ranges and/or a required secret header set by Cloudflare, then test that the direct hostname is refused. Note that internal requests bypass IP and header policies.
- Trust `CF-Connecting-IP` only once the bypass is closed.
- SSE: `Cache-Control: no-cache, no-transform`, a heartbeat every 15 to 25 seconds, no edge caching or buffering, and test through Cloudflare for idle timeouts.
- Never cache authenticated or personalized responses.
