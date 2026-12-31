import { PgBoss } from 'pg-boss';
import type { NodePgDatabase } from 'drizzle-orm/node-postgres';
import { ensureQueues, queueName } from './queue.js';
import { deliver } from './deliver.js';
import type { ChannelProvider } from './ports.js';

export async function startWorker<S extends Record<string, unknown>>(
  boss: PgBoss, db: NodePgDatabase<S>, providers: ChannelProvider[],
) {
  boss.on('error', (e) => console.error('pgboss_error', e.message)); // required listener
  await boss.start();
  await ensureQueues(boss);
  for (const p of providers) {
    await boss.work<{ deliveryId: string }>(
      queueName(p.channel),
      // Mobile Message allows 5 concurrent requests per account. groupConcurrency is enforced across replicas.
      { localConcurrency: 4, groupConcurrency: 4, batchSize: 1 },
      async ([job]) => { if (job) await deliver(db, p, job.data.deliveryId); },
    );
  }
  const shutdown = async () => { await boss.stop({ graceful: true, timeout: 30_000 }); process.exit(0); };
  process.once('SIGTERM', shutdown);
  process.once('SIGINT', shutdown);
}
