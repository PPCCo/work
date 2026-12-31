# pg-boss 12 reference

## API
```ts
import { PgBoss, fromDrizzle } from 'pg-boss';           // named import
const boss = new PgBoss(connectionString);               // or options object
boss.on('error', handler);                               // always attach
await boss.start();
await boss.createQueue(name, options);                   // before send/work
await boss.send(name, data, options);                    // returns id, or null if de-duplicated
await boss.work(name, options, async (jobs) => {});      // handler receives an ARRAY
await boss.schedule(name, cron, data, { tz, key });
await boss.stop({ graceful: true, timeout: 30_000 });
```
Enqueue inside a business transaction:
`db.transaction(async (tx) => { ...; await boss.send(q, data, { db: fromDrizzle(tx, sql) }) })`

## Defaults that bite
retryLimit 2 · retryDelay 0 (no backoff) · expireInSeconds 900 · unstarted jobs kept 14 days ·
completed jobs deleted after 7 days. Set all of these explicitly per queue.

## Options
Queue: `policy` (standard, short, singleton, stately, exclusive, key_strict_fifo), `deadLetter`
(queue must already exist), `retryLimit`, `retryDelay`, `retryBackoff`, `retryDelayMax`,
`expireInSeconds`, `retentionSeconds`, `deleteAfterSeconds`, `heartbeatSeconds` (>=10).
Send: `startAfter`, `singletonKey`, `priority`, `group: { id }`, `db`.
Work: `batchSize`, `localConcurrency` (per process), `groupConcurrency` (all processes),
`pollingIntervalSeconds`, `includeMetadata`.
Dead letters: `previewRedrive()` then `redrive(dlq, { limit })`. Redrive is a human action.

## Do not use (old or deprecated)
`teamSize`, `teamConcurrency`, `teamRefill`, `newJobCheckInterval*`, `onComplete: true`,
`expireInMinutes/Hours`, default import, `require('pg-boss')`, `getJobById` (use `findJobs`),
`cronWorkerIntervalSeconds`, `yugabytedb` backend.

## Operations
- Delivery is at-least-once. Every handler is idempotent and re-reads current state.
- Payloads carry IDs only: no names, addresses, message bodies or tokens.
- Own schema (`pgboss`). Never edit its tables or add Drizzle models that manage them.
- Production: run `pg-boss migrate` (or `plans --dry-run` for review) in the deploy step with a
  privileged role; run the app with `migrate: false, createSchema: false` and a DML-only role.
  `pg-boss doctor` checks schema drift. Test this role split before relying on it.
- `useListenNotify` needs a session connection (not PgBouncer transaction mode). Polling works
  without it.
- Count pool connections: (API pool + boss pool) x replicas must stay under the server limit.
- Cron: always pass `tz`. Missed runs are skipped unless `missed: 'once'`.
- pg-boss needs a long-running Node process. It does not run on Cloudflare Workers.
