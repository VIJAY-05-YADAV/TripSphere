# Incident simulation / RCA runbook

## Double booking
1. Reproduce with two simultaneous hold requests for the same room and overlapping dates.
2. Inspect request IDs, reservation rows, room inventory, and transaction logs.
3. Confirm isolation level and whether both transactions observed the same availability.
4. Mitigate with PostgreSQL SERIALIZABLE transaction retry or a normalized per-night inventory ledger guarded by atomic updates; add concurrent integration regression test.

## Stale inventory / expired hold
1. Find HOLD rows with `holdExpiresAt < now()`.
2. Verify Redis worker health and delayed job backlog.
3. Run a safe reconciliation task that expires stale holds in batches; never expire CONFIRMED rows.
4. Add restart/retry tests and metrics for oldest overdue hold.

## Payment mismatch
1. Compare reservation state with payment provider reference/status.
2. Verify callback signature and idempotency key in a real provider adapter.
3. Reconcile provider truth; do not confirm from a browser redirect alone.
4. Add duplicate/out-of-order callback regression tests.

## Provider outage
Use bounded timeouts, exponential backoff with jitter, circuit breaker, dead-letter queue and manual replay. Keep provider calls outside DB transactions. The included payment is sandbox-only and has no external callback.
