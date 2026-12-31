# Resend reference (Node SDK 6)

## Send
```ts
const { data, error } = await resend.emails.send(
  { from, to: [to], subject, html, text, replyTo, headers, tags },
  { idempotencyKey },                      // second argument
);                                          // returns { data, error }; check error
```
- Idempotency key: 1-256 chars, remembered 24 h. Send and batch-send endpoints support it.
  Same key + different payload is an error; concurrent duplicate gives 409.
- Batch: `resend.batch.send([...])`, up to 100 emails, no attachments or scheduledAt.
- Rate limit: 10 requests/s per team by default, shared by all keys. Honour `retry-after`.
- Free plan: 100/day and 3,000/month, counting sent and received. Quota errors are 429.
- Sending thresholds: bounce rate under 4%, complaint rate under 0.08%, or sending may pause.

## Webhooks
```ts
resend.webhooks.verify({ payload: rawBody,
  headers: { id, timestamp, signature },    // from svix-id, svix-timestamp, svix-signature
  webhookSecret });                          // throws if invalid
```
These parameter names are from SDK 6.51 types. Older examples using `secret` or `svix-*`
property names are wrong for this version. Verify the raw body, de-duplicate on `svix-id`,
and expect out-of-order delivery. Handle at least `email.delivered`, `email.bounced`,
`email.complained`, `email.suppressed`, `email.failed`, `suppression.added`.

## Domain and safety
- Send from a verified subdomain. Use separate subdomains for transactional (`notify.`) and
  marketing (`news.`). Publish SPF, DKIM and DMARC (start `p=none`, then tighten).
- Production API keys: sending access only, restricted to the domain, one per app and env.
- Turn open and click tracking off for the transactional domain (auth and signing links).
- Marketing uses Broadcasts with segments/topics and unsubscribe, never a loop over
  `emails.send`. Marketing and transactional consent are separate.
- Test recipients: `delivered@resend.dev`, `bounced@resend.dev`, `complained@resend.dev`
  [check against the current docs]. Never invent addresses at real domains.
- Do not add the Resend MCP server or official agent skills to the project (token cost).
