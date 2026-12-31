# Workflow: add or change a notification type
1. Spec: trigger event, recipient and how it is authorised, category, channels, dedupe key,
   timing, preference, cost per month estimate, retention.
2. Template per channel (versioned in code); GSM-7 and part-count test for SMS.
3. Call `requestNotification` inside the domain transaction.
4. Preferences UI and unsubscribe where the category requires it.
5. Tests: duplicate event, retry after timeout, suppressed recipient, webhook out of order.
6. Guard scan, then notification-reviewer. Fix BLOCK findings.
