# Assessment coverage matrix

| # | Handbook assessment | Included implementation / evidence |
|---|---|---|
| 01 | Travel frontend | Next.js search, property cards, room/date selection, traveler bookings, manager/admin metrics |
| 02 | Booking backend APIs | Express auth, properties, availability, holds, payment, reservations, cancellation |
| 03 | Reservation database | Prisma/PostgreSQL schema, relations, indexes, decimal money |
| 04 | Booking security | JWT, password hashing, RBAC dashboard, traveler ownership checks |
| 05 | Python pricing engine | FastAPI Decimal quote, seasonal/occupancy/discount/tax rules, pytest |
| 06 | FastAPI search/recommendation | Availability-aware API boundary and deterministic ranking endpoint |
| 07 | Reservation consistency | Transactional hold creation, overlap check, delayed expiry job, payment state transitions |
| 08 | Travel integrations | Sandbox payment adapter behavior, notification job queue foundation; maps/email/provider adapters documented as mock extension points |
| 09 | Docker travel stack | Compose for web, API, engine, PostgreSQL, Redis |
| 10 | Git collaboration | Suggested branch/commit workflow in CONTRIBUTING.md |
| 11 | Travel CI/CD | GitHub Actions quality workflow |
| 12 | Reservation testing | Domain invariant tests and Python API tests; concurrency scenarios documented for integration test extension |
| 13 | Travel API documentation | Swagger endpoint and Postman collection |
| 14 | Production deployment | Deployment checklist, HTTPS/reverse proxy/backup guidance |
| 15 | Incident simulation | RCA runbook for double booking, stale holds, payment mismatch, provider outage |

**Honest scope note:** this is a complete runnable educational baseline, not a production-certified OTA. Payment/email/maps are sandbox or documented adapter stubs. Run the test suite and perform deployment/security review before claiming production readiness.
