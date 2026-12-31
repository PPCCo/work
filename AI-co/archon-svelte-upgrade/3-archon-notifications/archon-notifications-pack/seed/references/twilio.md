# Twilio (secondary SMS provider: non-Australian numbers). Implement only when a product needs it.

## Use it when
The destination is outside Australia, or the product needs Verify (OTP), two-way numbers in
other countries, or WhatsApp/voice. For Australian SMS use Mobile Message: Twilio's AU list
price was US$0.0515 per segment; Mobile Message advertises about AU 2-4 cents (vendor pages,
Dec 2026; re-check before quoting).

## Rules
- Official `twilio` SDK 6. Authenticate with API key SID + secret, not the account Auth Token
  (the Auth Token is still needed to validate webhook signatures; store it as a secret).
- Send through a Messaging Service (`messagingServiceSid`) with a `statusCallback` HTTPS URL.
- Set `shortenUrls: false` for auth/signing links and a sensible `validityPeriod`.
- Assume message creation is NOT idempotent: `idempotent = false` in the adapter. On timeout or
  5xx mark `unknown` and reconcile; never automatically resend. [check current docs]
- Validate `X-Twilio-Signature` with `validateRequest(authToken, header, publicUrl, params)`
  (or `validateRequestWithBody` for JSON). Use the exact public URL, not the proxied one.
- Protect against SMS pumping: geo-permissions limited to served countries, per-number,
  per-IP and per-tenant limits, CAPTCHA or Turnstile on OTP requests. Prefer Verify for OTP.
- US A2P traffic from 10-digit numbers needs A2P 10DLC brand and campaign registration
  (allow weeks); toll-free numbers need their own verification.
- Honour STOP opt-outs and mirror them into the suppression table.
