---
name: resend-email
description: Use for sending email with Resend, email templates, domains, bounces, complaints, broadcasts or Resend webhooks.
---
Read references/resend.md. Use the installed `resend` SDK only (no MCP server).
- Pass `{ idempotencyKey }`; check `error`, the SDK does not throw for API errors.
- Always send a text part. Escape variables.
- Handle bounce and complaint by suppressing.
- Marketing goes through Broadcasts with separate consent and subdomain.
