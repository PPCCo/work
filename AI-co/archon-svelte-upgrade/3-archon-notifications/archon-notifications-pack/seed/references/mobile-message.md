# Mobile Message SMS API reference (condensed from mobilemessage.com.au/llms-full.txt)

Base `https://api.mobilemessage.com.au` · HTTP Basic · Australian mobiles only
(04xxxxxxxx or 614xxxxxxxx) · timestamps UTC · max 5 concurrent requests per account (429).
OpenAPI: https://mobilemessage.com.au/assets/openapi.json

## Send: POST /v1/messages
Header `Idempotency-Key` (kept 24 h; replay returns original with `Idempotency-Replay: true`;
different payload 422; still running 409).
Body: `messages[]` (max 10,000) of `{ to, message, sender, custom_ref?, unicode?,
scheduled_for?, shorten_urls? }`; top level `enable_unicode` (false), `max_parts` (10),
`shorten_urls`, `ignore_unsubscribes`.
Response: `results[]` with `status` success | error | blocked, `message_id`, `cost` (credits,
not cents). HTTP 200 does not mean each message succeeded.

## Traps
- With Unicode off, non-GSM characters are silently stripped. Normalise text first.
- `shorten_urls` defaults to the ACCOUNT setting. Always send `false` for signing/auth links.
  Short links expire after 90 days.
- `{optout}` expands to 20 characters. Alphanumeric senders cannot receive replies.
- `{first_name}` style placeholders are filled from provider contacts, else blank. Render
  text in your app and do not use them.
- GET by id/custom_ref and paginated history use DIFFERENT field names.

## Other endpoints
GET /v1/messages (`message_id` | `custom_ref` | filters; limit max 200) · DELETE /v1/messages
(cancel scheduled) · GET /v1/sends · POST /v1/list-send · /v1/contacts · /v1/lists ·
/v1/list-contacts · /v1/unsubscribes · GET /v1/inbound · GET /v1/account (credit_balance,
credit_price AUD ex GST, message_retention_days) · GET /v1/senders · /v1/webhooks ·
/v1/acma-registration · /v1/link-tracking.
Purchase endpoints (/v1/credit-purchases, /v1/dedicated-numbers) spend money: apps and agents
never call them; leave purchases disabled on API keys.
Never use GET /simple/send-sms.php (credentials in the URL).

## Webhooks
`status` payload: to, message, sender, received_at, status delivered|failed, message_id,
custom_ref, part_number, total_parts. One per part. `inbound` payload includes type
inbound|unsubscribe, original_message_id, original_custom_ref.
Signing (optional in the dashboard, REQUIRED by our standard): `X-MM-Timestamp`,
`X-MM-Signature` = hex HMAC-SHA256(secret, "{timestamp}.{raw_body}"); reject > 5 min skew.
Vector: secret abc123, ts 1754640000, body {"test":1} ->
52344b9592722e0241d82036e0920f4286bc0d47ba4624c5a1588193490a1efb
5 s timeout, up to 10 attempts over about 4 h, unordered.

## Account hardening and testing
One key per app/env, IP allow-list if egress IPs are static, zero-downtime rotation with two
keys, short message retention, billing and low-balance alerts.
Use a sandbox account in CI: no delivery or credits; numbers ending 000 fail; webhooks fire;
POST /v1/test-inbound simulates replies.
