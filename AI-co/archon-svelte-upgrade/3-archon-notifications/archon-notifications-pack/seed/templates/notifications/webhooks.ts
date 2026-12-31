import { createHmac, timingSafeEqual } from 'node:crypto';
import { Hono } from 'hono';
import { bodyLimit } from 'hono/body-limit';
import { and, eq, inArray } from 'drizzle-orm';
import type { NodePgDatabase } from 'drizzle-orm/node-postgres';
import { Resend } from 'resend';
import { z } from 'zod';
import { delivery, suppression, webhookEvent } from './schema.js';

export function verifyMobileMessage(raw: string, ts: string, sig: string, secret: string, nowSec = Date.now() / 1000) {
  if (!secret || !/^\d+$/.test(ts) || Math.abs(nowSec - Number(ts)) > 300) return false;
  const expected = Buffer.from(createHmac('sha256', secret).update(`${ts}.${raw}`).digest('hex'));
  const given = Buffer.from(sig);
  return given.length === expected.length && timingSafeEqual(given, expected);
}

type Status = 'accepted' | 'delivered' | 'failed';
// Webhooks arrive out of order: a status may only move forward.
const FROM: Record<Status, ('pending' | 'sending' | 'unknown' | 'accepted' | 'delivered')[]> = {
  accepted: ['pending', 'sending', 'unknown'],
  delivered: ['pending', 'sending', 'unknown', 'accepted'],
  failed: ['pending', 'sending', 'unknown', 'accepted', 'delivered'],
};

const SmsStatus = z.object({
  status: z.enum(['delivered', 'failed']),
  message_id: z.string(),
  custom_ref: z.uuid(),
  part_number: z.coerce.number().default(1),
});

export function webhookRoutes<S extends Record<string, unknown>>(
  db: NodePgDatabase<S>, secrets: { mobileMessage: string; resend: string; resendApiKey: string },
) {
  const app = new Hono();
  app.use('*', bodyLimit({ maxSize: 64 * 1024 }));
  const resend = new Resend(secrets.resendApiKey);

  async function apply(provider: string, key: string, id: string, status: Status, messageId: string) {
    await db.transaction(async (tx) => { // dedupe row and effect commit together
      const fresh = await tx.insert(webhookEvent).values({ provider, dedupeKey: key }).onConflictDoNothing().returning();
      if (!fresh.length) return;
      await tx.update(delivery).set({ status, providerMessageId: messageId, updatedAt: new Date() })
        .where(and(eq(delivery.id, id), eq(delivery.provider, provider), inArray(delivery.status, FROM[status])));
    });
  }

  app.post('/mobile-message/status', async (c) => {
    const raw = await c.req.text(); // verify the raw bytes BEFORE parsing
    if (!verifyMobileMessage(raw, c.req.header('x-mm-timestamp') ?? '', c.req.header('x-mm-signature') ?? '', secrets.mobileMessage)) {
      return c.body(null, 401);
    }
    let json: unknown;
    try { json = JSON.parse(raw); } catch { return c.body(null, 400); }
    const e = SmsStatus.safeParse(json);
    if (!e.success) return c.body(null, 204);
    const { message_id, part_number, status, custom_ref } = e.data;
    await apply('mobile-message', `${message_id}:${part_number}:${status}`, custom_ref, status, message_id);
    return c.body(null, 204);
  });

  app.post('/resend', async (c) => {
    const raw = await c.req.text();
    const headers = {
      id: c.req.header('svix-id') ?? '',
      timestamp: c.req.header('svix-timestamp') ?? '',
      signature: c.req.header('svix-signature') ?? '',
    };
    let event;
    try { event = resend.webhooks.verify({ payload: raw, headers, webhookSecret: secrets.resend }); }
    catch { return c.body(null, 401); }

    if (event.type === 'email.delivered' || event.type === 'email.bounced' || event.type === 'email.complained' || event.type === 'email.failed' || event.type === 'email.suppressed') {
      const [row] = await db.select().from(delivery)
        .where(and(eq(delivery.provider, 'resend'), eq(delivery.providerMessageId, event.data.email_id)));
      // Not recorded yet (webhook beat the worker): non-2xx makes Resend retry.
      if (!row) return c.body(null, 503);
      await apply('resend', headers.id, row.id, event.type === 'email.delivered' ? 'delivered' : 'failed', event.data.email_id);
      if (event.type === 'email.bounced' || event.type === 'email.complained' || event.type === 'email.suppressed') {
        await db.insert(suppression)
          .values({ channel: 'email', address: row.recipient, scope: 'all', reason: event.type })
          .onConflictDoNothing();
      }
    }
    return c.body(null, 204);
  });
  return app;
}
