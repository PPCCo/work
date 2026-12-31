// Reference schema. Adapt names/types to the project's Drizzle conventions.
import { sql } from 'drizzle-orm';
import { pgTable, uuid, text, timestamp, integer, jsonb, uniqueIndex, index, primaryKey, boolean } from 'drizzle-orm/pg-core';

const ts = (n: string) => timestamp(n, { withTimezone: true });

/** One business intent, e.g. "variation 42 needs approval". */
export const notification = pgTable('notification', {
  id: uuid('id').primaryKey().defaultRandom(),
  tenantId: uuid('tenant_id').notNull(),
  type: text('type').notNull(),
  category: text('category', { enum: ['security', 'transactional', 'reminder', 'marketing'] }).notNull(),
  dedupeKey: text('dedupe_key').notNull(),
  createdAt: ts('created_at').notNull().defaultNow(),
}, (t) => [uniqueIndex('notification_dedupe').on(t.tenantId, t.dedupeKey)]);

/** One channel + recipient. Its id is the provider idempotency key and custom_ref. */
export const delivery = pgTable('notification_delivery', {
  id: uuid('id').primaryKey().defaultRandom(),
  notificationId: uuid('notification_id').notNull().references(() => notification.id, { onDelete: 'cascade' }),
  tenantId: uuid('tenant_id').notNull(),
  channel: text('channel', { enum: ['email', 'sms', 'push'] }).notNull(),
  recipient: text('recipient').notNull(),
  // Rendered ONCE. A retry must send byte-identical content under the same idempotency key.
  payload: jsonb('payload').$type<{ subject?: string; text: string; html?: string }>().notNull(),
  status: text('status', { enum: ['pending', 'sending', 'unknown', 'accepted', 'delivered', 'failed', 'suppressed'] })
    .notNull().default('pending'),
  provider: text('provider'),
  providerMessageId: text('provider_message_id'),
  errorCode: text('error_code'),
  costUnits: integer('cost_units'),
  firstAttemptAt: ts('first_attempt_at'),
  createdAt: ts('created_at').notNull().defaultNow(),
  updatedAt: ts('updated_at').notNull().defaultNow(),
}, (t) => [
  uniqueIndex('delivery_once').on(t.notificationId, t.channel, t.recipient),
  index('delivery_provider_msg').on(t.provider, t.providerMessageId),
  index('delivery_tenant_recent').on(t.tenantId, t.channel, t.createdAt),
]);

export const webhookEvent = pgTable('provider_webhook_event', {
  provider: text('provider').notNull(),
  dedupeKey: text('dedupe_key').notNull(),
  receivedAt: ts('received_at').notNull().defaultNow(),
}, (t) => [primaryKey({ columns: [t.provider, t.dedupeKey] })]);

/** Checked immediately before every send. */
export const suppression = pgTable('notification_suppression', {
  channel: text('channel').notNull(),
  address: text('address').notNull(),
  scope: text('scope', { enum: ['all', 'marketing'] }).notNull(),
  reason: text('reason').notNull(),
  createdAt: ts('created_at').notNull().defaultNow(),
}, (t) => [primaryKey({ columns: [t.channel, t.address, t.scope] })]);

export const preference = pgTable('notification_preference', {
  userId: uuid('user_id').notNull(),
  type: text('type').notNull(),
  channel: text('channel').notNull(),
  enabled: boolean('enabled').notNull(),
}, (t) => [primaryKey({ columns: [t.userId, t.type, t.channel] })]);

export const deviceToken = pgTable('notification_device_token', {
  token: text('token').primaryKey(),
  userId: uuid('user_id').notNull(),
  platform: text('platform', { enum: ['ios', 'android'] }).notNull(),
  disabledAt: ts('disabled_at'),
  lastSeenAt: ts('last_seen_at').notNull().defaultNow(),
});

export const inAppNotification = pgTable('in_app_notification', {
  id: uuid('id').primaryKey().defaultRandom(),
  userId: uuid('user_id').notNull(),
  tenantId: uuid('tenant_id').notNull(),
  title: text('title').notNull(),
  body: text('body').notNull(),
  href: text('href'),
  readAt: ts('read_at'),
  createdAt: ts('created_at').notNull().defaultNow(),
}, (t) => [index('in_app_unread').on(t.userId, t.createdAt).where(sql`read_at is null`)]);

/** User-configurable reminders. A one-minute cron sweep claims due rows. */
export const reminder = pgTable('reminder', {
  id: uuid('id').primaryKey().defaultRandom(),
  tenantId: uuid('tenant_id').notNull(),
  subjectType: text('subject_type').notNull(),
  subjectId: uuid('subject_id').notNull(),
  nextRunAt: ts('next_run_at'),
  timezone: text('timezone').notNull(),
  rule: jsonb('rule').$type<{ everyDays?: number; maxSends: number }>().notNull(),
  sentCount: integer('sent_count').notNull().default(0),
}, (t) => [index('reminder_due').on(t.nextRunAt).where(sql`next_run_at is not null`)]);
