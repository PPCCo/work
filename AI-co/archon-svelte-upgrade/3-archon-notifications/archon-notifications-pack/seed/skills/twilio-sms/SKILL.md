---
name: twilio-sms
description: Use only when SMS must reach non-Australian numbers or a product needs Twilio (Verify OTP, US 10DLC).
---
Read references/twilio.md. Do not add the dependency unless the product requires it.
Implement the same ChannelProvider port with `idempotent: false`, validate webhook signatures,
and record country registration requirements as launch blockers.
