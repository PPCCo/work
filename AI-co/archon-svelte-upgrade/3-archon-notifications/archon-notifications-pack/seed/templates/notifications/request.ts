import { and, eq, gt, sql } from 'drizzle-orm';
import type { NodePgDatabase } from 'drizzle-orm/node-postgres';
import type { PgBoss } from 'pg-boss';
import { notification, delivery } from './schema.js';
import { enqueueDelivery } from './queue.js';
import type { Channel } from './ports.js';

export interface NotificationRequest {
  tenantId: string;
  type: string;
  category: 'security' | 'transactional' | 'reminder' | 'marketing';
  dedupeKey: string; // derived from the business event, never random
  deliveries: { channel: Channel; recipient: string; payload: { subject?: string; text: string; html?: string } }[];
  startAfter?: Date;
}

export const DAILY_SMS_CAP = 200; // make this per-plan configuration

export async function requestNotification<S extends Record<string, unknown>>(
  db: NodePgDatabase<S>, boss: PgBoss, req: NotificationRequest,
): Promise<'queued' | 'duplicate'> {
  return db.transaction(async (tx) => {
    const [n] = await tx.insert(notification)
      .values({ tenantId: req.tenantId, type: req.type, category: req.category, dedupeKey: req.dedupeKey })
      .onConflictDoNothing()
      .returning({ id: notification.id });
    if (!n) return 'duplicate';

    const smsCount = req.deliveries.filter((d) => d.channel === 'sms').length;
    if (smsCount > 0) {
      await tx.execute(sql`select pg_advisory_xact_lock(hashtext(${req.tenantId}))`);
      const [row] = await tx.select({ used: sql<number>`count(*)::int` }).from(delivery).where(and(
        eq(delivery.tenantId, req.tenantId), eq(delivery.channel, 'sms'),
        gt(delivery.createdAt, sql`now() - interval '24 hours'`),
      ));
      if ((row?.used ?? 0) + smsCount > DAILY_SMS_CAP) throw new Error('sms_daily_cap_exceeded');
    }

    for (const d of req.deliveries) {
      const [created] = await tx.insert(delivery)
        .values({ notificationId: n.id, tenantId: req.tenantId, ...d })
        .onConflictDoNothing()
        .returning({ id: delivery.id });
      if (created) await enqueueDelivery(boss, tx, d.channel, created.id, req.startAfter);
    }
    return 'queued';
  });
}
