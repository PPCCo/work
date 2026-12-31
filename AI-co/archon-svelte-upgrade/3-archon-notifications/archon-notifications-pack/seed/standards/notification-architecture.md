# Notification architecture standard

## Flow
```mermaid
flowchart LR
  C[SvelteKit / React Native] --> A[Hono API on Node]
  A -->|one DB transaction: domain change + notification + delivery + pg-boss job| P[(PostgreSQL)]
  P --> W[Worker service: same image, different start command]
  W --> R[Resend] & M[Mobile Message] & E[Expo Push] & T[Twilio - optional]
  R & M & T -->|signed webhooks| A
  A -->|in-app rows + SSE; Redis pub/sub only when >1 instance| C
```

## Decisions
1. pg-boss in the same database is the transactional outbox. Do not add a second outbox table
   and relay, or Redis as a queue.
2. If an API must run on Cloudflare Workers, it cannot host pg-boss: route the write to the
   Node API, or (with an ADR) write an outbox row that the Node worker relays.
3. Two records: `notification` (business intent, unique dedupe key) and
   `notification_delivery` (one channel and recipient; its id is the idempotency key and
   `custom_ref`). The queue is transport, these tables are the audit trail.
4. Content is rendered once and stored, so retries are identical. Purge payloads on the
   retention schedule (default 90 days); keep status and ids.
5. Outcomes are accepted, suppressed, rejected, retryable, unknown. `unknown` may be replayed
   only for providers with idempotency keys and only within 23 h; otherwise reconcile.
6. pg-boss is the only scheduler. Do not use provider `scheduled_for`/`scheduledAt`, so that
   cancellation, preferences and suppression are checked at send time.
7. Provider routing: email Resend; SMS +614 Mobile Message, other countries Twilio only if
   enabled (otherwise refuse); push Expo.

## Module layout (adapt to project convention)
`modules/notifications/{schema,ports,request,deliver,queue,worker,webhooks,providers/,templates/}`
Domain code calls `requestNotification` only.

## Types and default channels
| Notification | Category | Default | Escalation |
|---|---|---|---|
| OTP, password reset, security alert | security | email (OTP by SMS only if required) | none |
| Approval or action request to external person | transactional | email | SMS if phone given and tenant enables |
| Unanswered request | reminder | email | at most one SMS, configurable delay |
| Status change for app user | transactional | in-app + push | email if unread after a delay (opt-in) |
| Receipt, invoice, export ready | transactional | email | none |
| Deadline / user-configured reminder | reminder | push + in-app | email |
| Digest or report | reminder | email | none |
| Missing information nudge | reminder | in-app | none |
| Product news, offers | marketing | Resend Broadcast | none |

## Preferences and timing
Resolve: suppression > legal category > user preference > tenant setting > type default.
Reminders and marketing respect quiet hours (default 20:00-08:00, recipient time zone).

## Reminders
One-off: delayed job, and the handler re-checks that the reminder is still wanted.
Recurring or user-editable: `reminder` rows with `next_run_at`, claimed every minute by a
pg-boss schedule using `FOR UPDATE SKIP LOCKED`, which enqueues and advances the row in one
transaction. Dedupe key includes reminder id and scheduled time. Enforce `maxSends`.

## In-app and SSE
The table is the source of truth; SSE only says "something changed". Cookie or header auth,
never a token in the URL. Heartbeat about every 25 s, resume with `Last-Event-ID`, authorise
every query by user and tenant. React Native: push plus refetch on focus instead of SSE.

## Cost
- Cheapest adequate channel: in-app, then push, then email, then SMS.
- SMS: GSM-7, one part for templates (`max_parts` 2 as a ceiling), test worst-case variable
  lengths, no URL shorteners, per-tenant and per-recipient daily caps, record credits used.
- Never fan out SMS to a list without a cost preview and confirmation.
- Coalesce bursts into a digest. Alert on balance, quota, failure rate, DLQ depth and spend.
- Email fallback after a failed SMS is a new delivery with its own id, once only.

## Security
Secrets only in server secret stores, one per environment. Signed webhooks with raw-body
verification, size limit and replay protection. Recipients resolved server-side from
authorised records: no endpoint accepts arbitrary recipient plus free text. Escape all
template variables; strip CR/LF from subjects and names. Signing links: own HTTPS domain,
random single-purpose expiring token stored hashed, GET shows a page and only POST acts (link
scanners fetch URLs). Never log bodies, full numbers/addresses, OTPs or links with tokens.
Non-production sends only to sandboxes or an allow-list.

## Temporal seam
Domain workflow state lives in domain tables; handlers are thin and call pure services; only
`queue.ts` and `worker.ts` know pg-boss. Consider Temporal (ADR required) when one process
needs several of: waits of weeks with many signals, multi-step compensation, branching
approvals, versioning of in-flight runs, or per-instance history that operators must inspect.
Then Temporal orchestrates that workflow and still calls `requestNotification`.
