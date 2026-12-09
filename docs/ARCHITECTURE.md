# Architecture

```mermaid
graph TD
 Browser[Next.js UI] -->|HTTPS REST| API[Express API]
 API --> DB[(PostgreSQL / Prisma)]
 API --> Redis[(Redis + BullMQ)]
 API --> Engine[FastAPI pricing & ranking]
 Redis --> Worker[Expiry / notification worker]
```

Express is the single authoritative writer for reservation state. FastAPI receives calculation/search inputs and returns stateless results; it must not write booking inventory. PostgreSQL stores authoritative records. Redis is disposable infrastructure and must not be treated as a source of truth. Inventory overlap checks and hold creation occur in a database transaction. Hold creation uses PostgreSQL SERIALIZABLE isolation and retries Prisma serialization conflicts up to three attempts. For very high contention, prefer a per-room/per-night inventory ledger with atomic decrements and explicit retry/backoff.
