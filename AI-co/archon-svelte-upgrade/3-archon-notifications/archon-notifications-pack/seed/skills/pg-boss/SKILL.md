---
name: pg-boss
description: Use for background jobs, queues, delayed or cron work, retries and dead-letter queues in PostgreSQL (pg-boss 12).
---
Read references/pg-boss.md first; older pg-boss APIs are common in model memory.
- Named import `{ PgBoss }`; create queues before use; handler receives an array.
- Explicit retryLimit, retryDelay, retryBackoff, expireInSeconds, deadLetter.
- Transactional enqueue with `fromDrizzle`.
- At-least-once: design for duplicates. Graceful stop on SIGTERM.
- Worker is a separate Node process; never on Cloudflare Workers.
