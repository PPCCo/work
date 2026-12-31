import { and, eq, inArray } from 'drizzle-orm';
import type { NodePgDatabase } from 'drizzle-orm/node-postgres';
import { delivery, notification, suppression } from './schema.js';
import type { ChannelProvider } from './ports.js';

// Below the providers' 24 h idempotency retention: after this a resend could duplicate.
const SAFE_REPLAY_MS = 23 * 60 * 60 * 1000;

export class RetryDelivery extends Error {}

/** Idempotent job handler body. Throwing asks the queue to retry. */
export async function deliver<S extends Record<string, unknown>>(
  db: NodePgDatabase<S>, provider: ChannelProvider, deliveryId: string,
): Promise<void> {
  const [row] = await db.select({ d: delivery, category: notification.category })
    .from(delivery).innerJoin(notification, eq(notification.id, delivery.notificationId))
    .where(eq(delivery.id, deliveryId));
  if (!row) return;
  const { d, category } = row;
  if (!['pending', 'sending', 'unknown'].includes(d.status)) return; // already settled

  const update = (set: Partial<typeof delivery.$inferInsert>) =>
    db.update(delivery).set({ ...set, updatedAt: new Date() })
      // never overwrite a status a webhook has already advanced
      .where(and(eq(delivery.id, deliveryId), inArray(delivery.status, ['pending', 'sending', 'unknown'])));

  // A previous attempt may have reached the provider.
  if (d.status !== 'pending') {
    const tooOld = !d.firstAttemptAt || Date.now() - d.firstAttemptAt.getTime() > SAFE_REPLAY_MS;
    if (!provider.idempotent || tooOld) {
      await update({ status: 'unknown', errorCode: 'needs_reconciliation' });
      return; // alert + reconcile; never blind-resend
    }
  }

  const scopes: ('all' | 'marketing')[] = category === 'marketing' ? ['all', 'marketing'] : ['all'];
  const blocked = await db.select().from(suppression).where(and(
    eq(suppression.channel, d.channel), eq(suppression.address, d.recipient), inArray(suppression.scope, scopes),
  )).limit(1);
  if (blocked.length) { await update({ status: 'suppressed' }); return; }

  await update({ status: 'sending', provider: provider.name, firstAttemptAt: d.firstAttemptAt ?? new Date() });
  const out = await provider.send({ deliveryId, to: d.recipient, ...d.payload });

  switch (out.kind) {
    case 'accepted':
      await update({ status: 'accepted', providerMessageId: out.providerMessageId, costUnits: out.costUnits, errorCode: null });
      return;
    case 'suppressed':
      await update({ status: 'suppressed', errorCode: out.code });
      return;
    case 'rejected':
      await update({ status: 'failed', errorCode: out.code });
      return;
    case 'retryable':
      // keep 'unknown' if an earlier attempt may have reached the provider
      await update({ status: d.status === 'pending' ? 'pending' : 'unknown', errorCode: out.code });
      throw new RetryDelivery(out.code);
    case 'unknown':
      await update({ status: 'unknown', errorCode: out.code });
      if (provider.idempotent) throw new RetryDelivery(out.code);
      return;
  }
}
