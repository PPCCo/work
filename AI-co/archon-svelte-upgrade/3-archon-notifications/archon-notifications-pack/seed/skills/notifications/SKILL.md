---
name: notifications
description: Use when adding or changing any email, SMS, push, in-app or reminder notification, delivery tracking, preferences or unsubscribes.
---
1. Read the notification architecture standard (the sections you need).
2. Classify the type: security, transactional, reminder or marketing. Pick channels from the table.
3. Follow the add-notification workflow. Reuse templates/notifications; adapt, don't reinvent.
4. Load only the provider skill for the channel you are touching.
5. Run the notification tests and the guard scan. Then run the notification-reviewer agent.
