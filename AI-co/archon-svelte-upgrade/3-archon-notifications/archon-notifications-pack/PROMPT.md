# Task: add jobs and notifications capability to the Archon framework

You are updating **Archon**, my Claude Code framework for autonomous full-stack development, so
that apps it generates get background jobs (pg-boss) and notifications (Resend email, Mobile
Message SMS, Expo push, in-app, reminders, optional Twilio) that are secure, cheap to run and
correct under retries. Act as a principal engineer who owns the result.

The seed pack is in `./archon-notifications-pack/seed/`. It was researched on 31 December 2026.
You have no WebSearch, and your memory of these libraries is likely older than the pack.

## Source of truth
1. Existing Archon conventions decide structure, naming, format and process.
2. The project lockfile and installed `.d.ts` files decide API signatures.
3. The seed references decide provider behaviour.
4. Your memory comes last. If something is in none of 1-3, mark it `UNVERIFIED` in the file
   and in your report rather than presenting it as fact.
If the seed conflicts with Archon or with installed types, do not silently pick: follow the
order above and record the conflict. Use WebFetch on official docs only if it is available.

## Phase 0: discover (read only)
- Read CLAUDE.md, settings, and the inventory of skills, agents, commands, rules, hooks,
  standards, patterns, scripts, templates and workflows. Read the ones on Postgres, Drizzle,
  Hono, Redis, SvelteKit, React Native, security, testing, GitHub Actions, Northflank, Cloudflare.
- Learn how Archon registers and activates components, and whether it has its own validation,
  archive or changelog mechanisms.
- Note anything that already covers jobs, queues, email, SMS or push, and anything that
  contradicts the standard (for example BullMQ as default queue, or a Sender.net provider).
- Note the Hono, Drizzle and Node versions Archon targets.
Write `docs/plans/notifications.md` (or Archon's equivalent): files to add and change, conflicts,
assumptions, verification steps. Then continue without waiting, unless a stop condition applies.

## Phase 1: integrate
Adapt, do not copy blindly. For each seed item use Archon's frontmatter, naming, folder and
registration conventions, and merge with existing components instead of duplicating them.
- `standards/`, `rules/`: the architecture standard and short path-scoped rules.
- `skills/` + `references/`: six lean skills (keep each SKILL.md under about 60 lines). Put
  references beside the skill that loads them so they cost tokens only when used.
- `agents/notification-reviewer.md`, `workflows/`.
- A command (or Archon's equivalent) `add-notification` that runs the workflow from a short spec,
  and `notifications-audit` that runs the guard scan and the reviewer on an existing app.
- `hooks/settings.snippet.json` and `scripts/notification-guard*.mjs`: install the guard script
  where Archon keeps hooks and MERGE settings. Never replace, weaken or reorder existing
  permissions and hooks. Adjust the allowed module paths to Archon's real layout.
- `templates/`: add as Archon templates, adapted to its ORM, config and logging patterns. Fill
  none of the listed gaps by guessing; implement push adapter + receipts, reminder sweep, in-app
  + SSE, preferences, unsubscribe/inbound SMS, DLQ alert and payload purge with tests, following
  the standard. Twilio stays a skill and reference only.
- CI: merge the workflow snippet into Archon's GitHub Actions templates.
- Deployment: add a worker service to the Northflank templates (same image, worker start
  command), env var names in `.env.example` (names only), and health/shutdown settings.
- Update CLAUDE.md with no more than about 10 lines of pointers. Update indexes, architecture
  and security docs, scaffolding and project-generation templates so new apps get the module
  only when the app's spec needs notifications.
- Update existing agents and workflows (planner, backend, database, security review, testing,
  release) where they need one line to route to the new components.

## Guardrails
- Never send a real email, SMS or push, buy credits or numbers, register sender IDs, or change
  DNS or provider dashboards. List these as my actions.
- Never read, print or commit secrets or `.env` files.
- Do not install provider MCP servers or vendor agent skills.
- Do not upgrade Hono, Drizzle or other existing dependencies. Hono 5 is a breaking release; if
  Archon assumes Hono 4, keep templates compatible with 4 and report it.
- New dependencies: only those named here, exact versions, published at least 14 days ago.
- Work on a branch. No force push, no merge to main, no deletion of existing components; use
  Archon's archive process if something is superseded.
- Do not weaken a test, rule or hook to get a pass.

## Stop and ask only if
An existing Archon design decision would have to be reversed; a change needs production access,
spending or secrets; or two readings of the requirements would lead to materially different
data models. Otherwise choose the safer option, record the assumption and continue.

## Verification (show the evidence)
1. Generate a throwaway sample app from the updated framework.
2. Typecheck it and run the notification tests against a real temporary PostgreSQL. Add tests
   for: duplicate event, rollback leaves no job, unknown outcome, suppression, out-of-order and
   forged webhooks, reminder not sent twice across two workers, tenant isolation.
3. Run the guard tests, then confirm the installed hook blocks a deliberately bad write.
4. Run the reviewer agent in a fresh context over the diff and fix BLOCK findings.
5. Check activation: for five sample requests (add an SMS reminder, add a nightly job, add push,
   send a newsletter, unrelated CSS change) state which components would load and why.
6. Run Archon's own validation if it has one.

## Report
Files added and changed; conflicts and how you resolved them; test output; `UNVERIFIED` items;
what is not implemented; my go-live actions. State plainly anything you could not run.
