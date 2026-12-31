import { test, before, after } from 'node:test';
import assert from 'node:assert/strict';
import { createHmac, randomUUID } from 'node:crypto';
import pg from 'pg';
import { drizzle } from 'drizzle-orm/node-postgres';
import { eq } from 'drizzle-orm';
import { PgBoss } from 'pg-boss';
import * as s from '../notifications/schema.js';
import { ensureQueues, queueName } from '../notifications/queue.js';
import { requestNotification, type NotificationRequest } from '../notifications/request.js';
import { deliver, RetryDelivery } from '../notifications/deliver.js';
import { verifyMobileMessage, webhookRoutes } from '../notifications/webhooks.js';
import { mobileMessage } from '../notifications/providers/mobile-message.js';
import { smsSegments, toGsm } from '../notifications/sms-segments.js';
import { nextAllowed } from '../notifications/quiet-hours.js';
import type { ChannelProvider, SendOutcome } from '../notifications/ports.js';

const url = process.env.TEST_DATABASE_URL!; // throwaway database with the migrations applied
const pool = new pg.Pool({ connectionString: url });
const db = drizzle(pool);
const boss = new PgBoss(url);
before(async () => { boss.on('error', () => {}); await boss.start(); await ensureQueues(boss); });
after(async () => { await boss.stop({ graceful: false }); await pool.end(); });

const tenantId = randomUUID();
const req = (dedupeKey: string): NotificationRequest => ({
  tenantId, type: 'approval.requested', category: 'transactional', dedupeKey,
  deliveries: [{ channel: 'sms', recipient: '61412345678', payload: { text: 'Please review' } }],
});
const fake = (out: SendOutcome, idempotent = true) => {
  const calls: string[] = [];
  const p: ChannelProvider = { name: 'mobile-message', channel: 'sms', idempotent,
    async send(m) { calls.push(m.deliveryId); return out; } };
  return { p, calls };
};
const newDelivery = async () => {
  const key = randomUUID();
  await requestNotification(db, boss, req(key));
  const [n] = await db.select().from(s.notification).where(eq(s.notification.dedupeKey, key));
  const [d] = await db.select().from(s.delivery).where(eq(s.delivery.notificationId, n!.id));
  return d!.id;
};
const status = async (id: string) => (await db.select().from(s.delivery).where(eq(s.delivery.id, id)))[0]!.status;

test('same business event queues once', async () => {
  const key = randomUUID();
  assert.equal(await requestNotification(db, boss, req(key)), 'queued');
  assert.equal(await requestNotification(db, boss, req(key)), 'duplicate');
});

test('job is committed with the data and rolled back with it', async () => {
  const count = async () => (await pool.query('select count(*)::int c from pgboss.job where name=$1', [queueName('sms')])).rows[0].c;
  const before = await count();
  await assert.rejects(requestNotification(db, boss, { ...req(randomUUID()),
    deliveries: [...req('x').deliveries, { channel: 'bad' as never, recipient: 'x', payload: { text: 'x' } }] }));
  assert.equal(await count(), before);
});

test('accepted send is never repeated', async () => {
  const id = await newDelivery();
  const f = fake({ kind: 'accepted', providerMessageId: 'm1' });
  await deliver(db, f.p, id); await deliver(db, f.p, id);
  assert.equal(f.calls.length, 1);
});

test('unknown outcome: idempotent retries, non-idempotent stops', async () => {
  const a = await newDelivery();
  await assert.rejects(deliver(db, fake({ kind: 'unknown', code: 'network' }).p, a), RetryDelivery);
  const b = await newDelivery();
  const f = fake({ kind: 'unknown', code: 'network' }, false);
  await deliver(db, f.p, b); await deliver(db, f.p, b);
  assert.equal(f.calls.length, 1);
  assert.equal(await status(b), 'unknown');
});

test('suppressed recipient is not contacted', async () => {
  const id = await newDelivery();
  await db.insert(s.suppression).values({ channel: 'sms', address: '61412345678', scope: 'all', reason: 'test' }).onConflictDoNothing();
  const f = fake({ kind: 'accepted', providerMessageId: 'm' });
  await deliver(db, f.p, id);
  assert.equal(f.calls.length, 0);
  await db.delete(s.suppression);
});

test('a real worker picks the job up', async () => {
  const id = await newDelivery();
  const f = fake({ kind: 'accepted', providerMessageId: 'w1' });
  await boss.work<{ deliveryId: string }>(queueName('sms'), { groupConcurrency: 4, localConcurrency: 4, pollingIntervalSeconds: 0.5 },
    async ([job]) => { await deliver(db, f.p, job!.data.deliveryId); });
  for (let i = 0; i < 60 && (await status(id)) !== 'accepted'; i++) await new Promise((r) => setTimeout(r, 250));
  await boss.offWork(queueName('sms'));
  assert.equal(await status(id), 'accepted');
});

test('adapter sends the idempotency key and disables link rewriting', async () => {
  let seen: RequestInit | undefined;
  const p = mobileMessage({ username: 'u', password: 'p', sender: 'Brand', fetch: (async (_u: unknown, i: RequestInit) => {
    seen = i; return Response.json({ results: [{ status: 'success', message_id: 'abc', cost: 1 }] });
  }) as typeof fetch });
  const out = await p.send({ deliveryId: 'd1', to: '0412345678', text: 'hi' });
  assert.equal(out.kind, 'accepted');
  assert.equal((seen!.headers as Record<string, string>)['Idempotency-Key'], 'd1');
  assert.equal(JSON.parse(seen!.body as string).shorten_urls, false);
});

test('signature matches the published Mobile Message test vector', () => {
  const sig = '52344b9592722e0241d82036e0920f4286bc0d47ba4624c5a1588193490a1efb';
  assert.ok(verifyMobileMessage('{"test":1}', '1754640000', sig, 'abc123', 1754640000));
  assert.ok(!verifyMobileMessage('{"test":2}', '1754640000', sig, 'abc123', 1754640000));
  assert.ok(!verifyMobileMessage('{"test":1}', '1754640000', sig, 'abc123', 1754640000 + 301));
});

test('webhook: signed applies, unsigned rejected, status never regresses', async () => {
  const id = await newDelivery();
  await deliver(db, fake({ kind: 'accepted', providerMessageId: 'mm1' }).p, id);
  const app = webhookRoutes(db, { mobileMessage: 'k', resend: 'whsec_dGVzdA==', resendApiKey: 're_test' });
  const post = (st: string, good = true) => {
    const body = JSON.stringify({ status: st, message_id: 'mm1', custom_ref: id, part_number: 1 });
    const ts = String(Math.floor(Date.now() / 1000));
    return app.request('/mobile-message/status', { method: 'POST', body, headers: {
      'x-mm-timestamp': ts, 'x-mm-signature': good ? createHmac('sha256', 'k').update(`${ts}.${body}`).digest('hex') : 'no' } });
  };
  assert.equal((await post('delivered', false)).status, 401);
  assert.equal((await post('failed')).status, 204);
  await post('delivered');
  assert.equal(await status(id), 'failed');
});

test('segments', () => {
  assert.deepEqual(smsSegments('a'.repeat(160)), { encoding: 'gsm7', parts: 1 });
  assert.equal(smsSegments('a'.repeat(161)).parts, 2);
  assert.equal(smsSegments('€'.repeat(81)).parts, 2);
  assert.equal(smsSegments('hi 👋').encoding, 'ucs2');
  assert.equal(toGsm('Zoë’s “job”…'), 'Zoe\'s "job"...');
});

test('quiet hours', () => {
  const t = nextAllowed(new Date('2026-12-31T12:00:00Z'), 'Australia/Sydney'); // 23:00 local
  assert.equal(t.toISOString(), '2026-12-31T21:00:00.000Z'); // 08:00 local
});
