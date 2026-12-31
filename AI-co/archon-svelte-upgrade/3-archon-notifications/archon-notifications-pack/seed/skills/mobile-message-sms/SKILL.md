---
name: mobile-message-sms
description: Use for Australian SMS through Mobile Message, including sender IDs, delivery receipts, replies, opt-outs and SMS cost.
---
Read references/mobile-message.md and, for new sender IDs or marketing, references/compliance.md.
- POST /v1/messages with Idempotency-Key and custom_ref = delivery id.
- Check each result's status, not just HTTP.
- `shorten_urls: false`; normalise to GSM-7; check parts with smsSegments.
- At most 4 concurrent requests from workers (account limit 5).
- Never call purchase endpoints or the Simple API.
