# Workflow: go-live checklist (human actions; the agent prepares, a person performs)
- [ ] Resend domain verified, SPF/DKIM/DMARC, restricted key, webhook + secret.
- [ ] Sender ID registered (ACMA register for AU); webhook signing secret set; sandbox test passed.
- [ ] API key IP allow-list where possible; purchases disabled; balance alerts.
- [ ] Expo push credentials (APNs, FCM v1), enhanced security token, real-device test.
- [ ] pg-boss migration run; worker service deployed; SIGTERM grace period >= 35 s.
- [ ] Alerts: DLQ depth, oldest ready job, `unknown` deliveries, failure/bounce/complaint rates.
- [ ] Privacy notice lists providers; retention configured.
