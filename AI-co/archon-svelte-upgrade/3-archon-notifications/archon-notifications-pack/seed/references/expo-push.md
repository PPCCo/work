# Expo push reference

Server (`expo-server-sdk`): validate with `Expo.isExpoPushToken`; chunk with
`chunkPushNotifications` (max 100 per request); `sendPushNotificationsAsync` returns tickets in
order; store ticket ids; fetch `getPushNotificationReceiptsAsync` about 15 minutes later
(receipts are cleared after 24 h). A ticket is not delivery.
- `DeviceNotRegistered` (ticket or receipt): disable the token.
- `MessageRateExceeded`: back off. `InvalidCredentials`: alert, do not retry.
- Limit 600 notifications/s per project. Sending is free.
- Enable Enhanced Push Security and pass `accessToken`.
- No idempotency key: `idempotent = false`.

App (`expo-notifications`):
- Remote push needs a development/production build, not Expo Go on Android. Test on devices.
- Create the Android channel before asking for permission. Ask in context, after explaining
  why, never on first launch. Handle denial and the Settings route.
- `getExpoPushTokenAsync({ projectId })`; register with the authenticated API on login and on
  change; delete on logout; a token belongs to one user at a time.
- Payload: no secrets or sensitive personal data; `data` carries a type and an id; validate
  deep links against an allow-list and re-authorise after opening.

Web push (SvelteKit) is a separate optional channel (service worker + VAPID keys; on iOS only
for installed web apps). Do not build it unless the product asks.
