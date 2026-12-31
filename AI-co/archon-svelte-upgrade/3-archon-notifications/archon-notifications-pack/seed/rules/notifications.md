---
paths:
  - "**/notifications/**"
  - "**/jobs/**"
  - "**/webhooks/**"
---
# Notification and job rules
- Send only through `requestNotification`. Provider and pg-boss imports stay in these modules.
- Enqueue in the same transaction as the data change.
- Handlers are idempotent and re-check state, suppression and preferences before sending.
- Job payloads hold IDs only.
- Never auto-resend an `unknown` outcome on a non-idempotent provider or after 23 h.
- Set retries, backoff, expiry and dead-letter queue on every queue.
- Verify webhook signatures on the raw body before parsing; reject unsigned requests.
- Never set `ignore_unsubscribes: true`; send `shorten_urls: false`.
- No real sends from tests, scripts or agents. No secrets or message bodies in logs.
- Check APIs against the installed `.d.ts` files; do not rely on memory.
