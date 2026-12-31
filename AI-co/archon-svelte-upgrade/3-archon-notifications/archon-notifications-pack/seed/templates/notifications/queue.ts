// The only file (with worker.ts) allowed to import pg-boss.
import { PgBoss, fromDrizzle } from 'pg-boss';
import { sql } from 'drizzle-orm';
import type { Channel } from './ports.js';

export const queueName = (c: Channel) => `notify.${c}`;
export const DLQ = 'notify.dead';

/** Run once at deploy time and at worker start. */
export async function ensureQueues(boss: PgBoss) {
  await boss.createQueue(DLQ, { retentionSeconds: 30 * 86_400 }); // must exist first
  for (const c of ['email', 'sms', 'push'] as const) {
    await boss.createQueue(queueName(c), {
      policy: 'exclusive',          // one queued-or-active job per singletonKey
      deadLetter: DLQ,
      retryLimit: 6,                // whole window stays well inside the 24 h idempotency window
      retryDelay: 30,
      retryBackoff: true,
      retryDelayMax: 3600,
      expireInSeconds: 120,
    });
  }
}

/** Enqueue inside the caller's Drizzle transaction: the job commits or rolls back with the data. */
export async function enqueueDelivery(
  boss: PgBoss, tx: Parameters<typeof fromDrizzle>[0],
  channel: Channel, deliveryId: string, startAfter?: Date,
) {
  await boss.send(queueName(channel), { deliveryId }, {
    db: fromDrizzle(tx, sql),
    singletonKey: deliveryId,
    group: { id: channel },
    ...(startAfter ? { startAfter } : {}),
  });
}
