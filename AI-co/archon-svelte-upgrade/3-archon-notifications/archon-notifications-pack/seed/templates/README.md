Reference implementation, not a drop-in. Tested: strict tsc + 11 tests (unit and integration; Node 22,
PostgreSQL 16, pg-boss 12, drizzle 0.45, hono 5). Imports assume `nodenext` ESM.
Included: schema, ports, transactional enqueue, delivery handler, worker, Mobile Message and
Resend adapters, signed webhooks, segment counter, quiet hours.
NOT included (build from the standard): push adapter and receipt job, Twilio adapter, reminder
sweep, in-app API and SSE, preferences, unsubscribe and inbound-SMS handling, DLQ alerting,
payload purge. `quiet-hours.ts` and `ensureQueues` at API start-up are not wired in
(call `ensureQueues` at deploy time before the API enqueues). Known limits: SMS cap counts deliveries, not parts; delivery status for a
multipart SMS becomes "delivered" on the first delivered part unless another part fails.
To run the test: generate and apply the Drizzle migration to a throwaway database, set
TEST_DATABASE_URL, then `tsx --test tests/*.test.ts`.
